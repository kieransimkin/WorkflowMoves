#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import process from "node:process";
import { fileURLToPath } from "node:url";
import { evaluate, navigate, sha256, withBrowser } from "./cdp-browser.mjs";

function parseArgs(argv) {
  const result = {};
  for (let index = 0; index < argv.length; index += 1) {
    const value = argv[index];
    if (value === "--manifest") result.manifest = argv[++index];
    else if (value === "--url") result.url = argv[++index];
    else if (value === "--output-directory") result.outputDirectory = argv[++index];
    else if (value === "--json-out") result.jsonOut = argv[++index];
    else if (value === "--edge") result.edge = argv[++index];
    else throw new Error(`Unknown argument: ${value}`);
  }
  if (!result.manifest || !result.url || !result.outputDirectory || !result.jsonOut) throw new Error("--manifest, --url, --output-directory and --json-out are required");
  return result;
}

function inspectionExpression(rootSelector) {
  return `(()=>{
    const root=document.querySelector(${JSON.stringify(rootSelector)});if(!root)return {error:"effect root missing"};
    const rect=element=>{const r=element.getBoundingClientRect();return {top:r.top+scrollY,bottom:r.bottom+scrollY,left:r.left,width:r.width,height:r.height}};
    const directSections=[...root.querySelectorAll(":scope > section")].map(element=>({element:element.tagName.toLowerCase()+(element.id?"#"+element.id:"")+(element.classList.length?"."+[...element.classList].join("."):""),...rect(element)}));
    const controls=[...root.querySelectorAll("a,button,input,select,textarea,audio,summary,[tabindex]")].map(element=>({tag:element.tagName.toLowerCase(),text:(element.getAttribute("aria-label")||element.textContent||"").replace(/\\s+/g," ").trim(),href:element.href||null,disabled:!!element.disabled,tabIndex:element.tabIndex,rect:rect(element)}));
    const images=[...root.querySelectorAll("img")].map(element=>({src:element.currentSrc||element.src,alt:element.getAttribute("alt"),rect:rect(element)}));
    const scripts=[...document.scripts].map(element=>element.src).filter(Boolean);const styles=[...document.querySelectorAll('link[rel="stylesheet"]')].map(element=>element.href);
    return {title:document.title,rootCount:document.querySelectorAll(${JSON.stringify(rootSelector)}).length,rootRect:rect(root),documentWidth:Math.max(document.documentElement.scrollWidth,document.body?.scrollWidth||0),innerWidth,positiveHorizontalOverflow:Math.max(0,Math.max(document.documentElement.scrollWidth,document.body?.scrollWidth||0)-innerWidth),replacementCharacters:(document.documentElement.textContent.match(/\\uFFFD/g)||[]).length,mojibakeCandidates:(document.documentElement.textContent.match(/(?:Ã.|â€|ï¿½)/g)||[]).length,directSections,controls,images,audioCount:root.querySelectorAll("audio").length,chapterCount:root.querySelectorAll("[data-time][aria-controls]").length,downloadCount:root.querySelectorAll("[download]").length,calendarCount:root.querySelectorAll('a[href*="calendar"],a[href^="data:text/calendar"]').length,contactCount:root.querySelectorAll('a[href^="mailto:"]').length,emptyRouteCount:controls.filter(item=>item.tag==="a"&&!item.href).length,unnamedControlCount:controls.filter(item=>!item.text).length,imageAltMissing:images.filter(item=>item.alt===null).length,nullInlineStylesheets:[...document.querySelectorAll("style")].filter(element=>element.sheet===null).length,duplicateScripts:scripts.filter((value,index)=>scripts.indexOf(value)!==index),duplicateStyles:styles.filter((value,index)=>styles.indexOf(value)!==index)};
  })()`;
}

function assessViewport(viewport, data) {
  const tests = [];
  const add = (id, pass, evidence) => tests.push({ id, status: pass ? "PASS" : "FAIL", evidence });
  add(viewport.width === 1440 ? "E-010" : viewport.width === 900 ? "E-011" : "E-012", data.positiveHorizontalOverflow === 0, `${data.positiveHorizontalOverflow}px positive overflow`);
  add("E-013-ROOT", data.rootCount === 1, `${data.rootCount} effect roots`);
  const sequential = data.directSections.every((item, index, items) => index === 0 || item.top >= items[index - 1].top);
  add("E-013-SECTIONS", sequential, `${data.directSections.length} direct sections in document order`);
  add("E-014-ROUTES", data.emptyRouteCount === 0, `${data.controls.length} controls; ${data.emptyRouteCount} empty routes`);
  add("E-018-NAMES", data.unnamedControlCount === 0 && data.imageAltMissing === 0, `${data.unnamedControlCount} unnamed controls; ${data.imageAltMissing} missing image alt attributes`);
  add("E-019", data.replacementCharacters === 0 && data.mojibakeCandidates === 0, `${data.replacementCharacters} replacement characters; ${data.mojibakeCandidates} mojibake candidates`);
  add("E-020-ASSETS", data.duplicateScripts.length === 0 && data.duplicateStyles.length === 0 && data.nullInlineStylesheets === 0, `${data.duplicateScripts.length} duplicate scripts; ${data.duplicateStyles.length} duplicate styles; ${data.nullInlineStylesheets} null inline sheets`);
  return tests;
}

export async function runWordPressRender(options) {
  const manifestPath = path.resolve(options.manifest);
  const manifestText = await fs.readFile(manifestPath, "utf8");
  const manifest = JSON.parse(manifestText);
  await fs.mkdir(options.outputDirectory, { recursive: true });
  const errors = [];
  const networkFailures = [];
  const requestUrls = new Map();
  const results = await withBrowser(async client => {
    client.on("Log.entryAdded", event => { if (event.entry?.level === "error") errors.push({ type: "log", text: event.entry.text, url: event.entry.url || null }); });
    client.on("Runtime.exceptionThrown", event => errors.push({ type: "exception", text: event.exceptionDetails?.text || "Runtime exception", url: event.exceptionDetails?.url || null }));
    client.on("Network.requestWillBeSent", event => requestUrls.set(event.requestId, event.request?.url || null));
    client.on("Network.loadingFailed", event => networkFailures.push({ url: requestUrls.get(event.requestId) || null, errorText: event.errorText, blockedReason: event.blockedReason || null, canceled: event.canceled || false }));
    const captured = [];
    for (const viewport of manifest.preview.viewports) {
      await client.send("Emulation.setEmulatedMedia", { media: "screen", features: [] });
      await navigate(client, options.url, viewport, 1800);
      const data = await evaluate(client, inspectionExpression(manifest.effect.rootSelector));
      if (data?.error) throw new Error(data.error);
      const screenshot = await client.send("Page.captureScreenshot", { format: "png", fromSurface: true, captureBeyondViewport: false });
      const image = Buffer.from(screenshot.data, "base64");
      const screenshotName = `${viewport.name}-${viewport.width}.png`;
      await fs.writeFile(path.join(options.outputDirectory, screenshotName), image);
      await client.send("Emulation.setEmulatedMedia", { media: "screen", features: [{ name: "prefers-reduced-motion", value: "reduce" }] });
      const reducedMotion = await evaluate(client, `(()=>{const root=document.querySelector(${JSON.stringify(manifest.effect.rootSelector)});const animations=root&&root.getAnimations?root.getAnimations({subtree:true}):[];return {active:animations.filter(item=>item.playState==="running"&&Number(item.effect?.getComputedTiming?.().duration||0)>.02).map(item=>({name:item.animationName||item.id||"animation",duration:item.effect?.getComputedTiming?.().duration}))};})()`);
      captured.push({ ...viewport, ...data, reducedMotion, screenshot: screenshotName, screenshotSha256: sha256(image), tests: assessViewport(viewport, data) });
    }
    return captured;
  }, options);
  const tests = results.flatMap(item => item.tests.map(test => ({ ...test, viewport: item.name })));
  for (const result of results) tests.push({ id: "E-018-REDUCED-MOTION", viewport: result.name, status: result.reducedMotion.active.length ? "FAIL" : "PASS", evidence: `${result.reducedMotion.active.length} non-trivial running animations` });
  const localSnapshot = ["127.0.0.1", "localhost"].includes(new URL(options.url).hostname);
  const isFixtureDependency = item => localSnapshot && (/(?:\/fbrfg\/|site\.webmanifest|favicon|\.(?:woff2?|ttf)(?:\?|\s|$))/i.test(`${item.url || ""} ${item.text || ""}`) || /Access to font at .*example\.org/i.test(item.text || ""));
  const errorReviews = errors.filter(item => item.type === "log" && isFixtureDependency(item));
  const materialErrors = errors.filter(item => !errorReviews.includes(item));
  const networkReviews = networkFailures.filter(item => isFixtureDependency(item));
  const materialFailures = networkFailures.filter(item => !networkReviews.includes(item) && !item.canceled && !/ERR_ABORTED/i.test(item.errorText));
  tests.push({ id: "E-020-CONSOLE", status: materialErrors.length ? "FAIL" : "PASS", evidence: materialErrors.map(item => item.text).join(" | ") || `no uncaught browser error; ${errorReviews.length} local-snapshot dependency reviews` });
  tests.push({ id: "E-020-NETWORK", status: materialFailures.length ? "FAIL" : "PASS", evidence: materialFailures.map(item => item.errorText).join(" | ") || "no required network failure" });
  const failures = tests.filter(item => item.status === "FAIL");
  return {
    schema: "dance-moves-wordpress-render/v1", capturedAt: new Date().toISOString(), status: failures.length ? "FAIL" : "PASS",
    effectSlug: manifest.effect.slug, pageId: manifest.effect.pageId, url: options.url,
    artifactHashes: { manifest: sha256(Buffer.from(manifestText, "utf8")) },
    environment: { browser: "Microsoft Edge headless via DevTools Protocol", viewports: manifest.preview.viewports },
    results, tests, browserErrors: materialErrors, browserReviews: [...errorReviews, ...networkReviews], networkFailures: materialFailures, blockers: failures.map(item => `${item.id}/${item.viewport || "all"}: ${item.evidence}`)
  };
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const result = await runWordPressRender(options);
  await fs.mkdir(path.dirname(path.resolve(options.jsonOut)), { recursive: true });
  await fs.writeFile(options.jsonOut, `${JSON.stringify(result, null, 2)}\n`, "utf8");
  console.log(JSON.stringify({ status: result.status, failures: result.blockers, output: options.jsonOut }, null, 2));
  if (result.status !== "PASS") process.exitCode = 1;
}

const isMain = process.argv[1] && path.resolve(process.argv[1]).toLowerCase() === path.resolve(fileURLToPath(import.meta.url)).toLowerCase();
if (isMain) main().catch(error => { console.error(error.stack || String(error)); process.exitCode = 1; });
