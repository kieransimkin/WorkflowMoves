#!/usr/bin/env node

import crypto from "node:crypto";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import process from "node:process";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const SCHEMA = "dance-moves-css-property-audit/v1";
const DEFAULT_EDGE = process.env.DANCE_MOVES_EDGE || "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";

const LAYOUT_EXACT = new Set([
  "width", "height", "top", "right", "bottom", "left", "inset", "margin", "padding", "gap",
  "font-size", "line-height", "letter-spacing", "word-spacing", "flex-basis", "grid-template-columns",
  "grid-template-rows", "grid-auto-columns", "grid-auto-rows", "column-width", "column-gap", "row-gap"
]);
const PAINT_EXACT = new Set([
  "background", "background-position", "background-size", "background-image", "box-shadow", "text-shadow",
  "border-color", "border-radius", "fill", "stroke", "object-position", "mask", "mask-image", "mask-position",
  "mask-size", "-webkit-mask-image", "-webkit-mask-position", "-webkit-mask-size"
]);
const EXPENSIVE_EXACT = new Set([
  "filter", "backdrop-filter", "-webkit-backdrop-filter", "clip-path", "mix-blend-mode", "background-blend-mode",
  "perspective", "transform-style", "will-change"
]);
const COMPOSITOR_EXACT = new Set(["transform", "opacity"]);
const LAYOUT_PREFIXES = ["min-width", "max-width", "min-height", "max-height", "margin-", "padding-", "border-width", "border-*-width"];
const PAINT_PREFIXES = ["border-color", "border-", "background-", "mask-", "-webkit-mask-"];
const CONTINUOUS_TRIGGERS = new Set(["loop", "sensor", "raf", "pointer", "touch", "scroll", "waapi-loop"]);
const LAYOUT_READ = /getBoundingClientRect|getComputedStyle|offset(?:Width|Height|Top|Left)|scroll(?:Width|Height|Top|Left)|client(?:Width|Height|Top|Left)/g;
const STYLE_WRITE = /\.style\.(?:setProperty|[A-Za-z_$][\w$]*\s*=)|classList\.(?:add|remove|toggle|replace)|setAttribute\s*\(/g;

function parseArgs(argv) {
  const result = { runtimeUrl: null, edge: DEFAULT_EDGE, soakSeconds: 0 };
  for (let index = 0; index < argv.length; index += 1) {
    const value = argv[index];
    if (value === "--manifest") result.manifest = argv[++index];
    else if (value === "--json-out") result.jsonOut = argv[++index];
    else if (value === "--text-out") result.textOut = argv[++index];
    else if (value === "--runtime-url") result.runtimeUrl = argv[++index];
    else if (value === "--edge") result.edge = argv[++index];
    else if (value === "--soak-seconds") result.soakSeconds = Number(argv[++index]);
    else if (value === "--allow-review") result.allowReview = true;
    else throw new Error(`Unknown argument: ${value}`);
  }
  if (!result.manifest) throw new Error("--manifest is required");
  if (!result.jsonOut || !result.textOut) throw new Error("--json-out and --text-out are required");
  if (!Number.isFinite(result.soakSeconds) || result.soakSeconds < 0) throw new Error("--soak-seconds must be a non-negative number");
  return result;
}

function sha256(buffer) {
  return crypto.createHash("sha256").update(buffer).digest("hex").toUpperCase();
}

function normaliseProperty(property) {
  return String(property || "").replace(/[A-Z]/g, value => `-${value.toLowerCase()}`).toLowerCase();
}

function classifyProperty(property, value = "") {
  const name = normaliseProperty(property);
  if (name.startsWith("--")) return "custom-property";
  if (LAYOUT_EXACT.has(name) || LAYOUT_PREFIXES.some(prefix => prefix.includes("*") ? new RegExp(`^${prefix.replace("*", "[^-]+")}$`).test(name) : name === prefix || name.startsWith(prefix))) return "layout";
  if (PAINT_EXACT.has(name) || PAINT_PREFIXES.some(prefix => name.startsWith(prefix))) return "paint";
  if (EXPENSIVE_EXACT.has(name) || /(?:blur|drop-shadow)\(/i.test(value)) return "expensive-compositing";
  if (COMPOSITOR_EXACT.has(name)) return "compositor-candidate";
  return "other";
}

function lineNumber(text, index) {
  return text.slice(0, Math.max(0, index)).split("\n").length;
}

function compact(text, index, width = 220) {
  const start = Math.max(0, index - Math.floor(width / 3));
  const end = Math.min(text.length, start + width);
  const body = text.slice(start, end).replace(/\s+/g, " ").trim();
  return `${start ? "..." : ""}${body}${end < text.length ? "..." : ""}`;
}

function maskComments(text) {
  return text.replace(/\/\*[\s\S]*?\*\//g, value => value.replace(/[^\r\n]/g, " "));
}

function closingBracket(text, opening, openCharacter = "{", closeCharacter = "}") {
  let depth = 0;
  let quote = null;
  let escaped = false;
  for (let index = opening; index < text.length; index += 1) {
    const character = text[index];
    if (quote) {
      if (escaped) escaped = false;
      else if (character === "\\") escaped = true;
      else if (character === quote) quote = null;
      continue;
    }
    if (character === "\"" || character === "'") { quote = character; continue; }
    if (character === openCharacter) depth += 1;
    else if (character === closeCharacter) {
      depth -= 1;
      if (depth === 0) return index;
    }
  }
  return -1;
}

function cssBlocks(text) {
  const clean = maskComments(text);
  const blocks = [];
  const stack = [];
  let boundary = 0;
  let quote = null;
  let escaped = false;
  for (let index = 0; index < clean.length; index += 1) {
    const character = clean[index];
    if (quote) {
      if (escaped) escaped = false;
      else if (character === "\\") escaped = true;
      else if (character === quote) quote = null;
      continue;
    }
    if (character === "\"" || character === "'") { quote = character; continue; }
    if (character === "{") {
      const block = { header: clean.slice(boundary, index).trim(), start: index + 1, end: clean.length, parent: stack.at(-1) || null };
      blocks.push(block);
      stack.push(block);
      boundary = index + 1;
    } else if (character === "}") {
      const block = stack.pop();
      if (block) block.end = index;
      boundary = index + 1;
    } else if (character === ";" && stack.length === 0) {
      boundary = index + 1;
    }
  }
  return { clean, blocks };
}

function containingBlock(blocks, index) {
  return blocks.filter(block => block.start <= index && index < block.end).sort((a, b) => (a.end - a.start) - (b.end - b.start))[0] || null;
}

function ancestors(block) {
  const result = [];
  let current = block;
  while (current) { result.push(current); current = current.parent; }
  return result;
}

function keyframeNameFor(block) {
  for (const item of ancestors(block)) {
    const match = item.header.match(/^@(?:-webkit-)?keyframes\s+([^\s{]+)/i);
    if (match) return match[1];
  }
  return null;
}

function selectorFor(block) {
  for (const item of ancestors(block)) {
    if (!item.header.startsWith("@") && !/^(?:from|to|\d+(?:\.\d+)?%)$/i.test(item.header)) return item.header;
  }
  return null;
}

function decision(category, trigger, iterations) {
  const continuous = CONTINUOUS_TRIGGERS.has(trigger) || iterations === "infinite" || (Number.isFinite(iterations) && iterations > 1);
  if ((category === "layout" || category === "paint") && continuous) return "FAIL";
  if ((category === "layout" || category === "paint") && trigger === "unknown-dynamic") return "BLOCKED";
  if (category === "layout" || category === "paint" || category === "expensive-compositing") return "REVIEW";
  return "ALLOW";
}

function parseAnimationReferences(value, keyframeNames) {
  const names = keyframeNames.filter(name => new RegExp(`(^|[\\s,])${name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}(?=$|[\\s,])`).test(value));
  const duration = value.match(/(?:^|\s)(\d*\.?\d+)(ms|s)(?=\s|,|$)/i);
  const iterations = /\binfinite\b/i.test(value) ? "infinite" : (value.match(/(?:^|\s)(\d+(?:\.\d+)?)(?=\s|,|$)/)?.[1] || 1);
  return { names, duration: duration ? `${duration[1]}${duration[2]}` : null, iterations: iterations === "infinite" ? iterations : Number(iterations) };
}

function scanCss(text, source) {
  const { clean, blocks } = cssBlocks(text);
  const declarations = [];
  const keyframes = new Map();
  const consumers = new Map();
  const findings = [];
  const bottlenecks = [];
  const declarationPattern = /(?<![-\w])(--[A-Za-z0-9_-]+|[A-Za-z-]+)\s*:\s*([^;{}]+)/g;
  for (const match of clean.matchAll(declarationPattern)) {
    const property = normaliseProperty(match[1]);
    const value = match[2].trim();
    const block = containingBlock(blocks, match.index);
    const selector = selectorFor(block);
    const keyframe = keyframeNameFor(block);
    const record = { source, line: lineNumber(text, match.index), index: match.index, selector, property, value, keyframe, evidence: compact(text, match.index) };
    declarations.push(record);
    if (keyframe) {
      if (!keyframes.has(keyframe)) keyframes.set(keyframe, []);
      keyframes.get(keyframe).push(record);
    }
    for (const variable of value.matchAll(/var\((--[A-Za-z0-9_-]+)/g)) {
      if (!consumers.has(variable[1])) consumers.set(variable[1], []);
      consumers.get(variable[1]).push({ property, category: classifyProperty(property, value), selector, source, line: record.line });
    }
    const category = classifyProperty(property, value);
    if (!keyframe && (category === "expensive-compositing" || property === "will-change")) {
      bottlenecks.push({ type: property === "will-change" ? "permanent-will-change" : "expensive-compositing", status: "REVIEW", source, line: record.line, selector, property, value, evidence: record.evidence });
    }
    if (!keyframe && property === "position" && /^(fixed|sticky)$/i.test(value)) {
      bottlenecks.push({ type: "fixed-or-sticky-surface", status: "REVIEW", source, line: record.line, selector, property, value, evidence: record.evidence });
    }
  }

  const keyframeNames = [...keyframes.keys()];
  for (const declaration of declarations) {
    if (declaration.keyframe) continue;
    if (declaration.property === "animation" || declaration.property === "animation-name") {
      const reference = parseAnimationReferences(declaration.value, keyframeNames);
      for (const name of reference.names) {
        const unique = new Map(keyframes.get(name).map(item => [item.property, item]));
        for (const item of unique.values()) {
          const category = classifyProperty(item.property, item.value);
          const trigger = reference.iterations === "infinite" || reference.iterations > 1 ? "loop" : "state";
          const status = decision(category, trigger, reference.iterations);
          if (status !== "ALLOW") findings.push({ status, category, trigger, source: item.source, line: item.line, selector: declaration.selector, property: item.property, animation: name, duration: reference.duration, iterations: reference.iterations, customProperty: null, evidence: item.evidence });
        }
      }
    }
    if (declaration.property === "transition" || declaration.property === "transition-property") {
      const properties = new Set();
      for (const candidate of [...LAYOUT_EXACT, ...PAINT_EXACT, ...EXPENSIVE_EXACT, ...COMPOSITOR_EXACT]) {
        if (new RegExp(`(^|[\\s,])${candidate.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}(?=$|[\\s,])`).test(declaration.value)) properties.add(candidate);
      }
      if (/\ball\b/.test(declaration.value)) properties.add("all");
      for (const property of properties) {
        const category = property === "all" ? "unknown" : classifyProperty(property);
        // A state-only `transition: all` is still worth removing, but it is not
        // evidence that a costly property actually changes continuously. Keep
        // it visible for review; runtime animation inspection supplies the
        // concrete property list when the transition becomes active.
        const status = property === "all" ? "REVIEW" : decision(category, "state", 1);
        if (status !== "ALLOW") findings.push({ status, category, trigger: "state", source, line: declaration.line, selector: declaration.selector, property, animation: null, duration: declaration.value.match(/\d*\.?\d+(?:ms|s)/)?.[0] || null, iterations: 1, customProperty: null, evidence: declaration.evidence });
      }
    }
  }
  return { declarations, consumers, findings, bottlenecks, keyframes: Object.fromEntries([...keyframes].map(([name, items]) => [name, [...new Set(items.map(item => item.property))]])) };
}

function functionRanges(text) {
  const ranges = [];
  const pattern = /function\s*([A-Za-z_$][\w$]*)?\s*\([^)]*\)\s*\{/g;
  for (const match of text.matchAll(pattern)) {
    const opening = match.index + match[0].lastIndexOf("{");
    const end = closingBracket(text, opening);
    if (end > opening) ranges.push({ name: match[1] || "anonymous", start: opening + 1, end, body: text.slice(opening + 1, end) });
  }
  return ranges;
}

function innermostFunction(ranges, index) {
  return ranges.filter(range => range.start <= index && index < range.end).sort((a, b) => (a.end - a.start) - (b.end - b.start))[0] || null;
}

function triggerFor(range, sourceAround) {
  const value = `${range?.name || ""} ${sourceAround}`.toLowerCase();
  if (/orientation|sensor/.test(value)) return "sensor";
  if (/requestanimationframe|\braf\b|frame/.test(value)) return "raf";
  if (/pointer/.test(value)) return "pointer";
  if (/touch/.test(value)) return "touch";
  if (/cue/.test(value)) return "cue";
  if (/scroll/.test(value)) return "scroll";
  return "state";
}

function scanJavascript(text, source, consumers, scopedProperties = null) {
  const findings = [];
  const writes = [];
  const bottlenecks = [];
  const ranges = functionRanges(text);
  const literalSetProperty = /\.style\.setProperty\(\s*["']([^"']+)["']/g;
  for (const match of text.matchAll(literalSetProperty)) {
    const property = normaliseProperty(match[1]);
    const range = innermostFunction(ranges, match.index);
    const trigger = triggerFor(range, text.slice(Math.max(0, match.index - 160), match.index + 80));
    const applicable = !scopedProperties || !property.startsWith("--") || scopedProperties.has(property);
    const targets = property.startsWith("--") ? (consumers.get(property) || []) : [{ property, category: classifyProperty(property), selector: null, source, line: lineNumber(text, match.index) }];
    writes.push({ source, line: lineNumber(text, match.index), function: range?.name || null, property, trigger, applicable, consumers: targets, evidence: compact(text, match.index) });
    if (!applicable) continue;
    if (!targets.length) {
      findings.push({ status: "BLOCKED", category: "unknown", trigger: "unknown-dynamic", source, line: lineNumber(text, match.index), selector: null, property, animation: null, duration: null, iterations: null, customProperty: property, evidence: compact(text, match.index) });
    }
    for (const target of targets) {
      const status = decision(target.category, trigger, null);
      if (status !== "ALLOW") findings.push({ status, category: target.category, trigger, source, line: lineNumber(text, match.index), selector: target.selector, property: target.property, animation: null, duration: null, iterations: null, customProperty: property.startsWith("--") ? property : null, consumerSource: target.source, consumerLine: target.line, evidence: compact(text, match.index) });
    }
    if (property.startsWith("--") && targets.length >= 10) bottlenecks.push({ type: "broad-custom-property-invalidation", status: "REVIEW", source, line: lineNumber(text, match.index), property, consumerCount: targets.length, evidence: compact(text, match.index) });
  }

  const directWrite = /\.style\.([A-Za-z_$][\w$]*)\s*=/g;
  for (const match of text.matchAll(directWrite)) {
    const property = normaliseProperty(match[1]);
    const range = innermostFunction(ranges, match.index);
    const trigger = triggerFor(range, text.slice(Math.max(0, match.index - 160), match.index + 80));
    const category = classifyProperty(property);
    const status = decision(category, trigger, null);
    writes.push({ source, line: lineNumber(text, match.index), function: range?.name || null, property, trigger, consumers: [], evidence: compact(text, match.index) });
    if (status !== "ALLOW") findings.push({ status, category, trigger, source, line: lineNumber(text, match.index), selector: null, property, animation: null, duration: null, iterations: null, customProperty: null, evidence: compact(text, match.index) });
  }

  const dynamicSetProperty = /\.style\.setProperty\(\s*(?!["'])/g;
  for (const match of text.matchAll(dynamicSetProperty)) findings.push({ status: "BLOCKED", category: "unknown", trigger: "unknown-dynamic", source, line: lineNumber(text, match.index), selector: null, property: "dynamic setProperty", animation: null, duration: null, iterations: null, customProperty: null, evidence: compact(text, match.index) });

  for (const match of text.matchAll(/\.animate\s*\(/g)) {
    const start = match.index + match[0].length;
    const first = text.slice(start).match(/\S/)?.[0];
    const firstIndex = first ? start + text.slice(start).indexOf(first) : -1;
    if (!first || !["[", "{"].includes(first)) {
      findings.push({ status: "BLOCKED", category: "unknown", trigger: "unknown-dynamic", source, line: lineNumber(text, match.index), selector: null, property: "dynamic WAAPI keyframes", animation: null, duration: null, iterations: null, customProperty: null, evidence: compact(text, match.index) });
      continue;
    }
    const end = closingBracket(text, firstIndex, first, first === "[" ? "]" : "}");
    if (end < 0) continue;
    const keyframeText = text.slice(firstIndex + 1, end);
    const tail = text.slice(end + 1, Math.min(text.length, end + 400));
    const loop = /iterations\s*:\s*Infinity|iterations\s*:\s*[2-9]\d*/.test(tail);
    for (const propertyMatch of keyframeText.matchAll(/([A-Za-z_$][\w$-]*)\s*:/g)) {
      const property = normaliseProperty(propertyMatch[1]);
      if (["offset", "easing", "composite"].includes(property)) continue;
      const category = classifyProperty(property);
      const trigger = loop ? "waapi-loop" : "state";
      const status = decision(category, trigger, loop ? "infinite" : 1);
      if (status !== "ALLOW") findings.push({ status, category, trigger, source, line: lineNumber(text, firstIndex + propertyMatch.index), selector: null, property, animation: "WAAPI", duration: tail.match(/duration\s*:\s*([^,}\]]+)/)?.[1]?.trim() || null, iterations: loop ? "infinite" : 1, customProperty: null, evidence: compact(text, firstIndex + propertyMatch.index) });
    }
  }

  for (const range of ranges) {
    const childRanges = ranges.filter(child => child !== range && range.start <= child.start && child.end <= range.end);
    const owned = index => !childRanges.some(child => child.start <= index && index < child.end);
    const writesInRange = [...range.body.matchAll(STYLE_WRITE)].map(match => range.start + match.index).filter(owned);
    const readsInRange = [...range.body.matchAll(LAYOUT_READ)].map(match => range.start + match.index).filter(owned);
    if (writesInRange.some(write => readsInRange.some(read => read > write))) bottlenecks.push({ type: "read-after-write", status: "FAIL", source, line: lineNumber(text, Math.min(...writesInRange)), function: range.name, evidence: compact(text, Math.min(...writesInRange)) });
    const trigger = triggerFor(range, range.body.slice(0, 220));
    if (["sensor", "raf", "pointer", "touch", "cue", "scroll"].includes(trigger)) {
      const selectors = [...range.body.matchAll(/querySelector(?:All)?\s*\(/g)].length;
      const animationScans = [...range.body.matchAll(/getAnimations\s*\(/g)].length;
      const network = [...range.body.matchAll(/\bfetch\s*\(|XMLHttpRequest/g)].length;
      if (selectors) bottlenecks.push({ type: "hot-selector-query", status: "REVIEW", source, line: lineNumber(text, range.start), function: range.name, trigger, count: selectors });
      if (animationScans) bottlenecks.push({ type: "hot-animation-scan", status: "REVIEW", source, line: lineNumber(text, range.start), function: range.name, trigger, count: animationScans });
      // Static source cannot prove whether fetch/XHR occurs once during cue
      // loading or repeatedly inside a timed cue callback. Report the call for
      // review and let cue-handler timing/runtime traces determine the gate.
      if (network) bottlenecks.push({ type: "network-work-in-motion-adjacent-function", status: "REVIEW", source, line: lineNumber(text, range.start), function: range.name, trigger, count: network });
    }
    const pushes = [...range.body.matchAll(/\.push\s*\(/g)].length;
    if (pushes && !/(?:\.length\s*[><=]|\.splice\s*\(|\.shift\s*\(|\.slice\s*\(|maximum|limit|cap)/i.test(range.body)) bottlenecks.push({ type: "possibly-unbounded-retention", status: "REVIEW", source, line: lineNumber(text, range.start), function: range.name, count: pushes });
  }

  const counts = {
    listeners: [...text.matchAll(/\.addEventListener\s*\(/g)].length,
    timers: [...text.matchAll(/\bset(?:Timeout|Interval)\s*\(/g)].length,
    rafSites: [...text.matchAll(/\brequestAnimationFrame\s*\(/g)].length,
    observers: [...text.matchAll(/new\s+(?:Mutation|Resize|Intersection|Performance)Observer\s*\(/g)].length,
    selectorQueries: [...text.matchAll(/querySelector(?:All)?\s*\(/g)].length,
    animationScans: [...text.matchAll(/getAnimations\s*\(/g)].length
  };
  return { findings, writes, bottlenecks, counts };
}

function mergeConsumers(target, source) {
  for (const [name, items] of source) {
    if (!target.has(name)) target.set(name, []);
    target.get(name).push(...items);
  }
}

async function readSources(manifestPath, manifest) {
  const base = path.dirname(manifestPath);
  const candidate = path.resolve(base, manifest.effect.candidate);
  const sources = [];
  for (const item of manifest.effect.productionCss || []) sources.push({ type: "css", path: path.resolve(base, item), label: item });
  for (const item of manifest.effect.productionJs || []) sources.push({ type: "js", path: path.resolve(base, item), label: item });
  const html = await fs.readFile(candidate, "utf8");
  let index = 0;
  for (const match of html.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/gi)) sources.push({ type: "css", text: match[1], label: `${path.relative(base, candidate).replaceAll("\\", "/")}#inline-style-${++index}` });
  index = 0;
  for (const match of html.matchAll(/<script\b(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi)) {
    if (/type=["'](?:application\/ld\+json|speculationrules)/i.test(match[0])) continue;
    sources.push({ type: "js", text: match[1], label: `${path.relative(base, candidate).replaceAll("\\", "/")}#inline-script-${++index}` });
  }
  for (const source of sources) {
    if (source.text === undefined) source.text = await fs.readFile(source.path, "utf8");
    source.sha256 = sha256(Buffer.from(source.text, "utf8"));
  }
  const inventoryPath = path.resolve(base, manifest.effect.propertyInventory || "property-inventory.json");
  let propertyInventory = null;
  try {
    const inventoryText = await fs.readFile(inventoryPath, "utf8");
    propertyInventory = { path: inventoryPath, text: inventoryText, sha256: sha256(Buffer.from(inventoryText, "utf8")), data: JSON.parse(inventoryText) };
  } catch (error) {
    if (error.code !== "ENOENT") throw error;
  }
  return { candidate, candidateHash: sha256(Buffer.from(html, "utf8")), sources, propertyInventory };
}

class CdpClient {
  constructor(url) { this.url = url; this.nextId = 1; this.pending = new Map(); this.listeners = new Map(); }
  async connect() {
    this.socket = new WebSocket(this.url);
    this.socket.onmessage = event => {
      const message = JSON.parse(event.data);
      if (message.id) {
        const pending = this.pending.get(message.id);
        if (!pending) return;
        this.pending.delete(message.id);
        message.error ? pending.reject(new Error(message.error.message)) : pending.resolve(message.result || {});
      } else if (message.method) {
        for (const listener of this.listeners.get(message.method) || []) listener(message.params || {});
      }
    };
    await new Promise((resolve, reject) => { this.socket.onopen = resolve; this.socket.onerror = reject; });
  }
  send(method, params = {}) {
    const id = this.nextId++;
    this.socket.send(JSON.stringify({ id, method, params }));
    return new Promise((resolve, reject) => this.pending.set(id, { resolve, reject }));
  }
  on(method, listener) { this.listeners.set(method, [...(this.listeners.get(method) || []), listener]); }
  once(method, timeout = 30000) {
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error(`Timed out waiting for ${method}`)), timeout);
      const listener = params => { clearTimeout(timer); this.listeners.set(method, (this.listeners.get(method) || []).filter(item => item !== listener)); resolve(params); };
      this.on(method, listener);
    });
  }
  close() { this.socket?.close(); }
}

const delay = milliseconds => new Promise(resolve => setTimeout(resolve, milliseconds));

async function waitForFile(file, timeout = 15000) {
  const deadline = Date.now() + timeout;
  while (Date.now() < deadline) {
    try { return await fs.readFile(file, "utf8"); }
    catch (error) { if (!["ENOENT", "EBUSY", "EPERM", "EACCES"].includes(error.code)) throw error; await delay(50); }
  }
  throw new Error(`Timed out waiting for ${file}`);
}

function metricMap(metrics) {
  return Object.fromEntries((metrics.metrics || []).map(item => [item.name, item.value]));
}

function metricDelta(before, after, names) {
  return Object.fromEntries(names.map(name => [name, (after[name] || 0) - (before[name] || 0)]));
}

function resourceCensusScript(rootSelector) {
  return `(()=>{
    if(window.__danceMovesResourceCensus)return;
    const counts={listeners:0,timeouts:0,intervals:0,rafs:0,observers:0};
    const listenerTargets=new WeakMap();
    const nativeAdd=EventTarget.prototype.addEventListener;
    const nativeRemove=EventTarget.prototype.removeEventListener;
    const captureOf=options=>typeof options==="boolean"?options:!!(options&&options.capture);
    EventTarget.prototype.addEventListener=function(type,listener,options){
      if(listener){let byListener=listenerTargets.get(this);if(!byListener){byListener=new WeakMap();listenerTargets.set(this,byListener);}let keys=byListener.get(listener);if(!keys){keys=new Set();byListener.set(listener,keys);}const key=String(type)+"|"+captureOf(options);if(!keys.has(key)){keys.add(key);counts.listeners+=1;}}
      return nativeAdd.call(this,type,listener,options);
    };
    EventTarget.prototype.removeEventListener=function(type,listener,options){
      const keys=listener&&listenerTargets.get(this)?.get(listener);const key=String(type)+"|"+captureOf(options);if(keys?.delete(key))counts.listeners=Math.max(0,counts.listeners-1);
      return nativeRemove.call(this,type,listener,options);
    };
    const activeTimeouts=new Set();const nativeSetTimeout=window.setTimeout.bind(window);const nativeClearTimeout=window.clearTimeout.bind(window);
    window.setTimeout=function(callback,delay,...args){let id;const wrapped=typeof callback==="function"?function(...callArgs){activeTimeouts.delete(id);counts.timeouts=activeTimeouts.size;return callback.apply(this,callArgs);}:callback;id=nativeSetTimeout(wrapped,delay,...args);activeTimeouts.add(id);counts.timeouts=activeTimeouts.size;return id;};
    window.clearTimeout=function(id){activeTimeouts.delete(id);counts.timeouts=activeTimeouts.size;return nativeClearTimeout(id);};
    const activeIntervals=new Set();const nativeSetInterval=window.setInterval.bind(window);const nativeClearInterval=window.clearInterval.bind(window);
    window.setInterval=function(callback,delay,...args){const id=nativeSetInterval(callback,delay,...args);activeIntervals.add(id);counts.intervals=activeIntervals.size;return id;};
    window.clearInterval=function(id){activeIntervals.delete(id);counts.intervals=activeIntervals.size;return nativeClearInterval(id);};
    const activeRafs=new Set();const nativeRaf=window.requestAnimationFrame.bind(window);const nativeCancelRaf=window.cancelAnimationFrame.bind(window);
    window.requestAnimationFrame=function(callback){let id;id=nativeRaf(timestamp=>{activeRafs.delete(id);counts.rafs=activeRafs.size;return callback(timestamp);});activeRafs.add(id);counts.rafs=activeRafs.size;return id;};
    window.cancelAnimationFrame=function(id){activeRafs.delete(id);counts.rafs=activeRafs.size;return nativeCancelRaf(id);};
    for(const name of ["MutationObserver","ResizeObserver","IntersectionObserver"]){const Native=window[name];if(!Native)continue;window[name]=new Proxy(Native,{construct(Target,args){const instance=Reflect.construct(Target,args);let active=false;const observe=instance.observe?.bind(instance);if(observe)instance.observe=function(...observeArgs){if(!active){active=true;counts.observers+=1;}return observe(...observeArgs);};const disconnect=instance.disconnect?.bind(instance);if(disconnect)instance.disconnect=function(...disconnectArgs){if(active){active=false;counts.observers=Math.max(0,counts.observers-1);}return disconnect(...disconnectArgs);};return instance;}});}
    const snapshot=()=>{const probe=window.EPKEffectHarnessProbe?.snapshot?.();return {capturedAt:performance.now(),...counts,effectRoots:document.querySelectorAll(${JSON.stringify(rootSelector)}).length,retainedRecords:probe?.summary?.sampleCount??null,retainedMarks:probe?.marks?.length??null,probeOverflow:probe?.overflow??null,jsHeapUsedSize:performance.memory?.usedJSHeapSize??null};};
    window.__danceMovesResourceCensus=Object.freeze({snapshot});
  })();`;
}

function runtimeExpression(rootSelector) {
  return `(async()=>{
    const root=document.querySelector(${JSON.stringify(rootSelector)});
    if(!root)return {error:"root missing"};
    const classify=p=>{p=String(p).replace(/[A-Z]/g,x=>"-"+x.toLowerCase()).toLowerCase();if(${JSON.stringify([...LAYOUT_EXACT])}.includes(p)||/^(?:min|max)-(?:width|height)$|^(?:margin|padding)-|^(?:top|right|bottom|left)$/.test(p))return"layout";if(${JSON.stringify([...PAINT_EXACT])}.includes(p)||/^(?:background|border|mask|-webkit-mask)-/.test(p))return"paint";if(${JSON.stringify([...EXPENSIVE_EXACT])}.includes(p))return"expensive-compositing";if(p==="transform"||p==="opacity")return"compositor-candidate";return"other"};
    const bounds=e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height,coverage:Number(((Math.max(0,r.width)*Math.max(0,r.height))/(innerWidth*innerHeight)).toFixed(4))}};
    const animations=[];
    for(const animation of root.getAnimations({subtree:true})){
      const target=animation.effect&&animation.effect.target;const timing=animation.effect&&animation.effect.getComputedTiming?animation.effect.getComputedTiming():{};const props=new Set();
      for(const frame of animation.effect&&animation.effect.getKeyframes?animation.effect.getKeyframes():[])for(const key of Object.keys(frame))if(!["offset","computedOffset","easing","composite"].includes(key))props.add(key);
      animations.push({name:animation.animationName||animation.id||animation.constructor.name,playState:animation.playState,properties:[...props].map(property=>({property,category:classify(property)})),duration:Number.isFinite(timing.duration)?timing.duration:String(timing.duration),iterations:Number.isFinite(timing.iterations)?timing.iterations:String(timing.iterations),target:target?target.tagName.toLowerCase()+(target.id?"#"+target.id:"")+(target.classList&&target.classList.length?"."+[...target.classList].join("."):""):null,bounds:target?bounds(target):null});
    }
    const layers=[];const elements=[root,...root.querySelectorAll("*")].slice(0,5000);
    for(const element of elements){const c=getComputedStyle(element);const values={filter:c.filter,backdropFilter:c.backdropFilter,clipPath:c.clipPath,maskImage:c.maskImage,mixBlendMode:c.mixBlendMode,willChange:c.willChange,position:c.position,transform:c.transform,opacity:c.opacity};const noteworthy=Object.entries(values).filter(([key,value])=>value&&!(["none","normal","auto","1","static","matrix(1, 0, 0, 1, 0, 0)"].includes(value)));if(noteworthy.length){const box=bounds(element);layers.push({element:element.tagName.toLowerCase()+(element.id?"#"+element.id:"")+(element.classList.length?"."+[...element.classList].join("."):""),bounds:box,properties:Object.fromEntries(noteworthy)});}}
    const media=[...root.querySelectorAll("img,video,canvas,svg")].map(element=>({element:element.tagName.toLowerCase(),source:element.currentSrc||element.src||null,intrinsicWidth:element.naturalWidth||element.videoWidth||element.width?.baseVal?.value||element.width||null,intrinsicHeight:element.naturalHeight||element.videoHeight||element.height?.baseVal?.value||element.height||null,bounds:bounds(element)}));
    return {rootCount:document.querySelectorAll(${JSON.stringify(rootSelector)}).length,elementCount:elements.length,particleLikeCount:root.querySelectorAll('[class*="particle"],[class*="spark"],canvas').length,animations,layers,media};
  })()`;
}

async function captureRuntime(url, manifest, edgePath, soakSeconds = 0) {
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), "dance-moves-property-audit-"));
  const child = spawn(edgePath, ["--headless=new", "--disable-background-networking", "--disable-component-update", "--disable-default-apps", "--disable-extensions", "--disable-sync", "--inprivate", "--no-first-run", "--remote-debugging-port=0", `--user-data-dir=${profile}`, "about:blank"], { stdio: "ignore", windowsHide: true });
  let client;
  try {
    const activePort = (await waitForFile(path.join(profile, "DevToolsActivePort"))).trim().split(/\r?\n/);
    const created = await fetch(`http://127.0.0.1:${Number(activePort[0])}/json/new?${encodeURIComponent("about:blank")}`, { method: "PUT" });
    const target = await created.json();
    client = new CdpClient(target.webSocketDebuggerUrl);
    await client.connect();
    await Promise.all([client.send("Page.enable"), client.send("Runtime.enable"), client.send("Performance.enable"), client.send("HeapProfiler.enable"), client.send("Log.enable"), client.send("Network.enable")]);
    await client.send("Page.addScriptToEvaluateOnNewDocument", { source: resourceCensusScript(manifest.effect.rootSelector) });
    const errors = [];
    const networkFailures = [];
    const networkRequests = [];
    client.on("Log.entryAdded", event => { if (["error", "warning"].includes(event.entry?.level)) errors.push({ level: event.entry.level, text: event.entry.text, url: event.entry.url || null }); });
    client.on("Runtime.exceptionThrown", event => errors.push({ level: "error", text: event.exceptionDetails?.text || "Runtime exception", url: event.exceptionDetails?.url || null }));
    client.on("Network.loadingFailed", event => networkFailures.push({ errorText: event.errorText, blockedReason: event.blockedReason || null, canceled: event.canceled || false }));
    client.on("Network.requestWillBeSent", event => networkRequests.push({ url: event.request?.url || null, type: event.type || null, initiatorType: event.initiator?.type || null }));
    const results = [];
    for (const [viewportIndex, viewport] of manifest.preview.viewports.entries()) {
      await client.send("Emulation.setDeviceMetricsOverride", { width: viewport.width, height: viewport.height, deviceScaleFactor: 1, mobile: false, screenWidth: viewport.width, screenHeight: viewport.height });
      const loaded = client.once("Page.loadEventFired");
      await client.send("Page.navigate", { url });
      await loaded;
      await delay(1800);
      const expression = runtimeExpression(manifest.effect.rootSelector);
      const initial = await client.send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
      const state = initial.result.value;
      if (state?.error) { results.push({ viewport, error: state.error }); continue; }
      const resourceBefore = await client.send("Runtime.evaluate", { expression: "window.__danceMovesResourceCensus?.snapshot?.()", returnByValue: true }).then(result => result.result.value);
      const beforeControl = metricMap(await client.send("Performance.getMetrics"));
      await client.send("Runtime.evaluate", { expression: `(async()=>{const root=document.querySelector(${JSON.stringify(manifest.effect.rootSelector)});window.DanceMovesClayStars?.setParameters?.({enabled:false});for(let i=0;i<90;i++){await new Promise(requestAnimationFrame);window.DanceMovesClayStars?.setMotion?.({x:Math.sin(i/9),y:Math.cos(i/11),source:"property-audit",timestamp:performance.now()});}return !!root;})()`, awaitPromise: true, returnByValue: true });
      const afterControl = metricMap(await client.send("Performance.getMetrics"));
      const beforeCandidate = afterControl;
      await client.send("Runtime.evaluate", { expression: `(async()=>{window.DanceMovesClayStars?.setParameters?.({enabled:true});for(let i=0;i<90;i++){await new Promise(requestAnimationFrame);window.DanceMovesClayStars?.setMotion?.({x:Math.sin(i/9),y:Math.cos(i/11),source:"property-audit",timestamp:performance.now()});}window.DanceMovesClayStars?.reset?.();return true;})()`, awaitPromise: true, returnByValue: true });
      const afterCandidate = metricMap(await client.send("Performance.getMetrics"));
      let soak = null;
      if (soakSeconds > 0 && viewportIndex === 0) {
        await client.send("HeapProfiler.collectGarbage");
        const soakBefore = await client.send("Runtime.evaluate", { expression: "window.__danceMovesResourceCensus?.snapshot?.()", returnByValue: true }).then(result => result.result.value);
        const soakRun = await client.send("Runtime.evaluate", { expression: `(async()=>{const duration=${Number(soakSeconds) * 1000};const started=performance.now();let frames=0;window.DanceMovesClayStars?.setParameters?.({enabled:true});while(performance.now()-started<duration){await new Promise(requestAnimationFrame);frames+=1;window.DanceMovesClayStars?.setMotion?.({x:Math.sin(frames/9),y:Math.cos(frames/11),source:"property-audit-soak",timestamp:performance.now()});if(frames%120===0)window.DanceMoves?.fireCue?.({name:"PROPERTY AUDIT SOAK",type:"SECTION",time:(performance.now()-started)/1000});}window.DanceMovesClayStars?.reset?.();return {requestedMilliseconds:duration,elapsedMilliseconds:performance.now()-started,frames};})()`, awaitPromise: true, returnByValue: true });
        await client.send("HeapProfiler.collectGarbage");
        const soakAfter = await client.send("Runtime.evaluate", { expression: "window.__danceMovesResourceCensus?.snapshot?.()", returnByValue: true }).then(result => result.result.value);
        soak = { seconds: soakSeconds, run: soakRun.result.value, before: soakBefore, after: soakAfter };
      }
      const resourceAfter = await client.send("Runtime.evaluate", { expression: "window.__danceMovesResourceCensus?.snapshot?.()", returnByValue: true }).then(result => result.result.value);
      const names = ["LayoutCount", "RecalcStyleCount", "LayoutDuration", "RecalcStyleDuration", "TaskDuration", "JSHeapUsedSize"];
      results.push({ viewport, ...state, controlDelta: metricDelta(beforeControl, afterControl, names), candidateDelta: metricDelta(beforeCandidate, afterCandidate, names), resources: { before: resourceBefore, after: resourceAfter }, soak, positiveHorizontalOverflow: await client.send("Runtime.evaluate", { expression: "Math.max(0,Math.max(document.documentElement.scrollWidth,document.body.scrollWidth)-innerWidth)", returnByValue: true }).then(result => result.result.value) });
    }
    return { url, browser: "Microsoft Edge headless via DevTools Protocol", capturedAt: new Date().toISOString(), soakSeconds, results, errors, networkFailures, networkRequests };
  } finally {
    try { client?.close(); } catch {}
    try { child.kill(); } catch {}
    await delay(200);
    await fs.rm(profile, { recursive: true, force: true });
  }
}

function runtimeFindings(runtime) {
  const findings = [];
  const bottlenecks = [];
  if (!runtime) return { findings, bottlenecks };
  for (const result of runtime.results || []) {
    if (result.error) { findings.push({ status: "BLOCKED", category: "runtime", trigger: "runtime", property: "root", source: runtime.url, line: null, selector: null, evidence: result.error }); continue; }
    for (const animation of result.animations || []) for (const property of animation.properties || []) {
      const status = decision(property.category, animation.iterations === Infinity || animation.iterations === "Infinity" || animation.iterations > 1 ? "loop" : "state", animation.iterations);
      if (status !== "ALLOW") findings.push({ status, category: property.category, trigger: "runtime-animation", source: runtime.url, line: null, selector: animation.target, property: property.property, animation: animation.name, duration: animation.duration, iterations: animation.iterations, bounds: animation.bounds, viewport: result.viewport, evidence: `runtime ${animation.playState}` });
    }
    for (const layer of result.layers || []) {
      if (layer.bounds.coverage > 1 || (layer.bounds.coverage > .75 && (layer.properties.willChange || layer.properties.filter || layer.properties.backdropFilter))) bottlenecks.push({ type: "oversized-or-costly-layer", status: "REVIEW", source: runtime.url, viewport: result.viewport, element: layer.element, bounds: layer.bounds, properties: layer.properties });
    }
    for (const media of result.media || []) {
      const decodedPixels = (Number(media.intrinsicWidth) || 0) * (Number(media.intrinsicHeight) || 0);
      const renderedPixels = (Number(media.bounds?.width) || 0) * (Number(media.bounds?.height) || 0);
      if (decodedPixels > 16777216 || (renderedPixels > 0 && decodedPixels > renderedPixels * 4)) bottlenecks.push({ type: "oversized-decoded-media", status: "REVIEW", source: runtime.url, viewport: result.viewport, element: media.element, mediaSource: media.source, decodedPixels, renderedPixels, bounds: media.bounds });
    }
    bottlenecks.push({ type: "runtime-resource-census", status: "REVIEW", source: runtime.url, viewport: result.viewport, particleLikeCount: result.particleLikeCount, before: result.resources?.before || null, after: result.resources?.after || null });
    const resourceKeys = ["listeners", "timeouts", "intervals", "rafs", "observers", "effectRoots"];
    for (const scope of [{ name: "capture", data: result.resources }, { name: "five-minute-soak", data: result.soak }]) {
      const before = scope.data?.before;
      const after = scope.data?.after;
      if (!before || !after) continue;
      for (const key of resourceKeys) {
        const delta = (Number(after[key]) || 0) - (Number(before[key]) || 0);
        if (delta > 0) bottlenecks.push({ type: "runtime-resource-growth", status: key === "effectRoots" ? "FAIL" : "REVIEW", source: runtime.url, viewport: result.viewport, scope: scope.name, resource: key, before: before[key], after: after[key], delta });
      }
      const heapGrowth = (Number(after.jsHeapUsedSize) || 0) - (Number(before.jsHeapUsedSize) || 0);
      if (heapGrowth > 10 * 1024 * 1024) bottlenecks.push({ type: "runtime-heap-growth", status: "REVIEW", source: runtime.url, viewport: result.viewport, scope: scope.name, before: before.jsHeapUsedSize, after: after.jsHeapUsedSize, deltaBytes: heapGrowth });
      if (after.probeOverflow) bottlenecks.push({ type: "harness-probe-overflow", status: "BLOCKED", source: runtime.url, viewport: result.viewport, scope: scope.name });
    }
    const controlLayouts = result.controlDelta?.LayoutCount || 0;
    const candidateLayouts = result.candidateDelta?.LayoutCount || 0;
    if (candidateLayouts > controlLayouts + 2) bottlenecks.push({ type: "motion-layout-delta", status: "REVIEW", source: runtime.url, viewport: result.viewport, controlLayouts, candidateLayouts });
    if (result.positiveHorizontalOverflow > 0) findings.push({ status: "FAIL", category: "layout", trigger: "runtime", source: runtime.url, line: null, selector: null, property: "horizontal-overflow", viewport: result.viewport, evidence: `${result.positiveHorizontalOverflow}px` });
  }
  let localSnapshot = false;
  try {
    localSnapshot = ["127.0.0.1", "localhost"].includes(new URL(runtime.url).hostname);
  } catch {}
  for (const error of runtime.errors || []) {
    const dependencyEvidence = `${error.url || ""} ${error.text || ""}`;
    const localSnapshotDependency = localSnapshot && (
      /(?:\/fbrfg\/|site\.webmanifest|favicon|\.(?:woff2?|ttf)(?:\?|\s|$))/i.test(dependencyEvidence)
      || /Access to font at .*example\.org/i.test(dependencyEvidence)
    );
    bottlenecks.push({
      type: localSnapshotDependency ? "local-snapshot-dependency" : (error.level === "warning" ? "console-warning" : "console-error"),
      status: error.level === "warning" || localSnapshotDependency ? "REVIEW" : "BLOCKED",
      source: error.url || runtime.url,
      detail: error.text
    });
  }
  const repeated = new Map();
  for (const failure of runtime.networkFailures || []) {
    const key = `${failure.errorText}|${failure.blockedReason || ""}`;
    repeated.set(key, (repeated.get(key) || 0) + 1);
  }
  for (const [detail, count] of repeated) if (count > 1) bottlenecks.push({ type: "repeated-network-failure", status: "REVIEW", source: runtime.url, detail, count });
  try {
    const pageHost = new URL(runtime.url).hostname;
    const thirdParty = new Map();
    for (const request of runtime.networkRequests || []) {
      if (!request.url || !/^https?:/i.test(request.url)) continue;
      const host = new URL(request.url).hostname;
      if (host !== pageHost && !host.endsWith(`.${pageHost}`)) thirdParty.set(host, (thirdParty.get(host) || 0) + 1);
    }
    for (const [host, count] of thirdParty) bottlenecks.push({ type: "third-party-network-activity", status: "REVIEW", source: runtime.url, host, count });
  } catch {}
  return { findings, bottlenecks };
}

export async function auditManifest(manifestFile, options = {}) {
  const manifestPath = path.resolve(manifestFile);
  const manifest = JSON.parse(await fs.readFile(manifestPath, "utf8"));
  const loaded = await readSources(manifestPath, manifest);
  const consumers = new Map();
  const propertyFindings = [];
  const bottlenecks = [];
  const javascriptWrites = [];
  const sourceInventory = [];
  for (const source of loaded.sources.filter(item => item.type === "css")) {
    const result = scanCss(source.text, source.label);
    mergeConsumers(consumers, result.consumers);
    propertyFindings.push(...result.findings);
    bottlenecks.push(...result.bottlenecks);
    sourceInventory.push({ path: source.label, type: source.type, sha256: source.sha256, bytes: Buffer.byteLength(source.text, "utf8"), keyframes: result.keyframes });
  }
  let scopedProperties = null;
  if (loaded.propertyInventory) {
    scopedProperties = new Set();
    const inventoryLabel = path.relative(path.dirname(manifestPath), loaded.propertyInventory.path).replaceAll("\\", "/");
    for (const write of loaded.propertyInventory.data.writes || []) {
      for (const rawProperty of write.properties || []) {
        const property = normaliseProperty(rawProperty);
        scopedProperties.add(property);
        if (!consumers.has(property)) consumers.set(property, []);
        consumers.get(property).push({
          property: normaliseProperty(write.consumer),
          category: write.classification || classifyProperty(write.consumer),
          selector: write.selector || null,
          source: inventoryLabel,
          line: lineNumber(loaded.propertyInventory.text, Math.max(0, loaded.propertyInventory.text.indexOf(rawProperty)))
        });
      }
    }
    sourceInventory.push({ path: inventoryLabel, type: "property-inventory", sha256: loaded.propertyInventory.sha256, bytes: Buffer.byteLength(loaded.propertyInventory.text, "utf8"), writes: scopedProperties.size });
  }
  for (const source of loaded.sources.filter(item => item.type === "js")) {
    const result = scanJavascript(source.text, source.label, consumers, scopedProperties);
    propertyFindings.push(...result.findings);
    bottlenecks.push(...result.bottlenecks);
    javascriptWrites.push(...result.writes);
    sourceInventory.push({ path: source.label, type: source.type, sha256: source.sha256, bytes: Buffer.byteLength(source.text, "utf8"), counts: result.counts });
  }
  const runtime = options.runtimeUrl ? await captureRuntime(options.runtimeUrl, manifest, options.edge || DEFAULT_EDGE, options.soakSeconds || 0) : null;
  const runtimeResult = runtimeFindings(runtime);
  propertyFindings.push(...runtimeResult.findings);
  bottlenecks.push(...runtimeResult.bottlenecks);
  const blockers = [...propertyFindings, ...bottlenecks].filter(item => item.status === "FAIL" || item.status === "BLOCKED");
  const reviews = [...propertyFindings, ...bottlenecks].filter(item => item.status === "REVIEW");
  return {
    schema: SCHEMA,
    capturedAt: new Date().toISOString(),
    effect: { slug: manifest.effect.slug, pageId: manifest.effect.pageId, rootSelector: manifest.effect.rootSelector },
    manifest: { path: path.relative(process.cwd(), manifestPath).replaceAll("\\", "/"), sha256: sha256(await fs.readFile(manifestPath)), candidate: path.relative(process.cwd(), loaded.candidate).replaceAll("\\", "/"), candidateSha256: loaded.candidateHash },
    status: blockers.length ? (blockers.some(item => item.status === "FAIL") ? "FAIL" : "BLOCKED") : "PASS",
    summary: { sources: sourceInventory.length, propertyFindings: propertyFindings.length, bottlenecks: bottlenecks.length, failures: blockers.filter(item => item.status === "FAIL").length, blocked: blockers.filter(item => item.status === "BLOCKED").length, reviews: reviews.length, customProperties: consumers.size, javascriptWrites: javascriptWrites.length },
    sourceInventory,
    customPropertyConsumers: Object.fromEntries([...consumers].sort(([a], [b]) => a.localeCompare(b))),
    javascriptWrites,
    propertyFindings,
    bottlenecks,
    runtime,
    blockers: blockers.map(item => `${item.type || item.property}: ${item.source || "unknown"}${item.line ? `:${item.line}` : ""}`)
  };
}

export function humanReport(result) {
  const lines = [
    `# CSS/property and bottleneck audit: ${result.effect.slug}`,
    "",
    `Status: **${result.status}**`,
    "",
    `- Sources: ${result.summary.sources}`,
    `- Property findings: ${result.summary.propertyFindings}`,
    `- Bottlenecks: ${result.summary.bottlenecks}`,
    `- Failures: ${result.summary.failures}`,
    `- Blocked: ${result.summary.blocked}`,
    `- Review findings: ${result.summary.reviews}`,
    `- Custom properties resolved: ${result.summary.customProperties}`,
    `- JavaScript style/custom-property writes: ${result.summary.javascriptWrites}`,
    "",
    "## Blocking findings",
    ""
  ];
  if (!result.blockers.length) lines.push("None.");
  else for (const blocker of result.blockers) lines.push(`- ${blocker}`);
  lines.push("", "## Property findings", "");
  if (!result.propertyFindings.length) lines.push("None.");
  else for (const item of result.propertyFindings) lines.push(`- **${item.status}** ${item.category} \`${item.property}\` via ${item.trigger}${item.animation ? ` (${item.animation})` : ""} — ${item.source}${item.line ? `:${item.line}` : ""}${item.selector ? ` — \`${item.selector}\`` : ""}`);
  lines.push("", "## Bottlenecks", "");
  if (!result.bottlenecks.length) lines.push("None.");
  else for (const item of result.bottlenecks) lines.push(`- **${item.status}** ${item.type} — ${item.source || "runtime"}${item.line ? `:${item.line}` : ""}${item.function ? ` — \`${item.function}\`` : ""}`);
  lines.push("", "## Runtime coverage", "");
  if (!result.runtime) lines.push("Not run.");
  else for (const item of result.runtime.results || []) {
    lines.push(`- ${item.viewport?.name || item.viewport?.width}px: ${item.rootCount || 0} root, ${item.animations?.length || 0} active animations, ${item.layers?.length || 0} highlighted layers, ${item.particleLikeCount ?? "unknown"} particle-like nodes, overflow ${item.positiveHorizontalOverflow ?? "unknown"}px.`);
    if (item.resources?.before && item.resources?.after) lines.push(`  - Resource census before/after: listeners ${item.resources.before.listeners}/${item.resources.after.listeners}; timers ${item.resources.before.timeouts + item.resources.before.intervals}/${item.resources.after.timeouts + item.resources.after.intervals}; rAFs ${item.resources.before.rafs}/${item.resources.after.rafs}; observers ${item.resources.before.observers}/${item.resources.after.observers}; roots ${item.resources.before.effectRoots}/${item.resources.after.effectRoots}; retained records ${item.resources.before.retainedRecords ?? "n/a"}/${item.resources.after.retainedRecords ?? "n/a"}.`);
    if (item.soak) lines.push(`  - Soak: requested ${item.soak.seconds}s, observed ${(item.soak.run?.elapsedMilliseconds / 1000).toFixed(2)}s and ${item.soak.run?.frames ?? 0} frames; listeners ${item.soak.before.listeners}/${item.soak.after.listeners}; timers ${item.soak.before.timeouts + item.soak.before.intervals}/${item.soak.after.timeouts + item.soak.after.intervals}; rAFs ${item.soak.before.rafs}/${item.soak.after.rafs}; observers ${item.soak.before.observers}/${item.soak.after.observers}; roots ${item.soak.before.effectRoots}/${item.soak.after.effectRoots}.`);
  }
  return `${lines.join("\n")}\n`;
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const result = await auditManifest(options.manifest, options);
  await fs.mkdir(path.dirname(path.resolve(options.jsonOut)), { recursive: true });
  await fs.mkdir(path.dirname(path.resolve(options.textOut)), { recursive: true });
  await fs.writeFile(options.jsonOut, `${JSON.stringify(result, null, 2)}\n`, "utf8");
  await fs.writeFile(options.textOut, humanReport(result), "utf8");
  console.log(JSON.stringify({ status: result.status, summary: result.summary, json: options.jsonOut, text: options.textOut }, null, 2));
  if (result.status !== "PASS") process.exitCode = 1;
}

const isMainModule = process.argv[1]
  && path.resolve(process.argv[1]).toLowerCase() === path.resolve(fileURLToPath(import.meta.url)).toLowerCase();
if (isMainModule) main().catch(error => { console.error(error.stack || String(error)); process.exitCode = 1; });
