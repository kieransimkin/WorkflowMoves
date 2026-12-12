#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import process from "node:process";
import { fileURLToPath } from "node:url";
import { evaluate, navigate, sha256, withBrowser } from "./cdp-browser.mjs";

function parseArgs(argv) {
  const result = { durationSeconds: 5 };
  for (let index = 0; index < argv.length; index += 1) {
    const value = argv[index];
    if (value === "--manifest") result.manifest = argv[++index];
    else if (value === "--url") result.url = argv[++index];
    else if (value === "--json-out") result.jsonOut = argv[++index];
    else if (value === "--duration-seconds") result.durationSeconds = Number(argv[++index]);
    else if (value === "--edge") result.edge = argv[++index];
    else throw new Error(`Unknown argument: ${value}`);
  }
  if (!result.manifest || !result.url || !result.jsonOut) throw new Error("--manifest, --url and --json-out are required");
  if (!Number.isFinite(result.durationSeconds) || result.durationSeconds <= 0) throw new Error("--duration-seconds must be positive");
  return result;
}

function captureExpression(manifest, enabled, durationSeconds) {
  const defaults = Object.fromEntries(manifest.parameters.map(item => [item.id, item.default]));
  defaults["effect-enabled"] = enabled;
  return `(async()=>{
    const manifest=${JSON.stringify(manifest)};
    const adapter=window.EPKEffectUnderTest;
    const probe=window.EPKEffectHarnessProbe;
    if(!adapter||!probe)return {error:"harness adapter or probe missing"};
    adapter.configure(manifest);adapter.reset();adapter.registerCueHandlers?.(probe);
    adapter.applyParameters(${JSON.stringify(defaults)},"effect-enabled");
    probe.start({maximumSamples:manifest.budgets.maximumSamples});
    const started=performance.now();let frames=0;let cues=0;
    while(performance.now()-started<${Number(durationSeconds) * 1000}){
      await new Promise(requestAnimationFrame);frames+=1;
      adapter.setMotion({x:Math.sin(frames/9),y:Math.cos(frames/11),source:${JSON.stringify(enabled ? "candidate" : "control")},timestamp:performance.now()});
      if(frames%30===0&&manifest.cues.length){adapter.fireCue(manifest.cues[cues%manifest.cues.length]);cues+=1;}
    }
    await new Promise(requestAnimationFrame);await new Promise(requestAnimationFrame);
    const metrics=probe.stop();const effect=adapter.snapshot();adapter.reset();
    return {enabled:${enabled ? "true" : "false"},requestedSeconds:${Number(durationSeconds)},observedFrames:frames,cues,metrics,effect};
  })()`;
}

function assess(manifest, control, candidate) {
  const tests = [];
  const add = (id, pass, evidence) => tests.push({ id, status: pass ? "PASS" : "FAIL", evidence });
  const refresh = candidate.metrics.summary.refreshIntervalMilliseconds || candidate.metrics.summary.frame.p50 || 16.667;
  const raf = candidate.metrics.named["raf:flush"] || candidate.metrics.summary.raf;
  const cueTotal = candidate.metrics.named["cue:total-dispatch"] || candidate.metrics.summary.cue;
  const handlers = Object.entries(candidate.metrics.named).filter(([name]) => name.startsWith("cue:") && name !== "cue:total-dispatch");
  const droppedDelta = (candidate.metrics.summary.droppedFramePercent || 0) - (control.metrics.summary.droppedFramePercent || 0);
  add("P-040-RAF", !raf.count || raf.p95 <= refresh * manifest.budgets.rafFrameShare, `rAF p95 ${raf.p95 ?? "n/a"} ms; frame ${refresh} ms`);
  add("P-040-LONG-TASK", candidate.metrics.summary.longTaskCount === 0, `${candidate.metrics.summary.longTaskCount} long tasks`);
  add("P-040-DROPPED-DELTA", droppedDelta <= manifest.budgets.droppedFrameDeltaPercentagePoints, `${droppedDelta.toFixed(3)} percentage points`);
  add("P-043-CUE-TOTAL", !cueTotal.count || cueTotal.p95 <= refresh * manifest.budgets.cueTotalFrameShare, `cue total p95 ${cueTotal.p95 ?? "n/a"} ms`);
  add("P-043-CUE-HANDLERS", handlers.every(([, item]) => !item.count || item.p95 <= refresh * manifest.budgets.cueHandlerFrameShare), handlers.map(([name, item]) => `${name}=${item.p95}ms`).join(", ") || "no cue fired in window");
  add("P-045-BUFFER", !candidate.metrics.overflow && !candidate.metrics.counters.unattributedHandlers, `overflow=${candidate.metrics.overflow}; unattributed=${candidate.metrics.counters.unattributedHandlers}`);
  add("P-045-ROOT", candidate.effect?.rootFound === true, `rootFound=${candidate.effect?.rootFound}`);
  return { refreshIntervalMilliseconds: refresh, droppedFrameDeltaPercentagePoints: droppedDelta, tests };
}

export async function runPerformanceBudget(options) {
  const manifestPath = path.resolve(options.manifest);
  const manifestText = await fs.readFile(manifestPath, "utf8");
  const manifest = JSON.parse(manifestText);
  const viewport = manifest.preview.viewports[0];
  const browserLogs = [];
  const browserResult = await withBrowser(async client => {
    client.on("Log.entryAdded", event => { if (event.entry?.level === "error") browserLogs.push({ type: "log", text: event.entry.text, url: event.entry.url || null }); });
    client.on("Runtime.exceptionThrown", event => browserLogs.push({ type: "exception", text: event.exceptionDetails?.text || "Runtime exception", url: event.exceptionDetails?.url || null }));
    await navigate(client, options.url, viewport, 2000);
    const control = await evaluate(client, captureExpression(manifest, false, options.durationSeconds));
    if (control?.error) throw new Error(control.error);
    const candidate = await evaluate(client, captureExpression(manifest, true, options.durationSeconds));
    if (candidate?.error) throw new Error(candidate.error);
    return { control, candidate };
  }, options);
  const assessed = assess(manifest, browserResult.control, browserResult.candidate);
  const localSnapshot = ["127.0.0.1", "localhost"].includes(new URL(options.url).hostname);
  const fixtureReviews = browserLogs.filter(item => localSnapshot && item.type === "log" && (/site\.webmanifest|favicon|Access to font at .*example\.org/i.test(item.text) || /(?:\/fbrfg\/|site\.webmanifest|favicon|\.(?:woff2?|ttf)(?:\?|\s|$))/i.test(item.url || "")));
  const materialBrowserErrors = browserLogs.filter(item => !fixtureReviews.includes(item));
  assessed.tests.push({ id: "P-046-CONSOLE", status: materialBrowserErrors.length ? "FAIL" : "PASS", evidence: materialBrowserErrors.map(item => item.text).join(" | ") || `no uncaught browser error; ${fixtureReviews.length} local-snapshot dependency reviews` });
  const failures = assessed.tests.filter(item => item.status === "FAIL");
  return {
    schema: "dance-moves-performance-budget/v1",
    capturedAt: new Date().toISOString(),
    status: failures.length ? "FAIL" : "PASS",
    effectSlug: manifest.effect.slug,
    url: options.url,
    environment: { browser: "Microsoft Edge headless via DevTools Protocol", device: "desktop browser automation", viewportWidth: viewport.width, viewportHeight: viewport.height, refreshRateHz: assessed.refreshIntervalMilliseconds ? 1000 / assessed.refreshIntervalMilliseconds : null },
    artifactHashes: { manifest: sha256(Buffer.from(manifestText, "utf8")), candidate: manifest.effect.productionHashes },
    durationSeconds: options.durationSeconds,
    control: browserResult.control,
    candidate: browserResult.candidate,
    droppedFrameDeltaPercentagePoints: assessed.droppedFrameDeltaPercentagePoints,
    tests: assessed.tests,
    physicalGates: [
      { id: "P-041", status: "BLOCKED", evidence: "requires nominated physical 60 Hz device capture" },
      { id: "P-042", status: "BLOCKED", evidence: "requires nominated physical 120 Hz device capture" }
    ],
    blockers: failures.map(item => `${item.id}: ${item.evidence}`),
    browserErrors: materialBrowserErrors,
    browserReviews: fixtureReviews
  };
}

async function main() {
  const options = parseArgs(process.argv.slice(2));
  const result = await runPerformanceBudget(options);
  await fs.mkdir(path.dirname(path.resolve(options.jsonOut)), { recursive: true });
  await fs.writeFile(options.jsonOut, `${JSON.stringify(result, null, 2)}\n`, "utf8");
  console.log(JSON.stringify({ status: result.status, tests: result.tests, output: options.jsonOut }, null, 2));
  if (result.status !== "PASS") process.exitCode = 1;
}

const isMain = process.argv[1] && path.resolve(process.argv[1]).toLowerCase() === path.resolve(fileURLToPath(import.meta.url)).toLowerCase();
if (isMain) main().catch(error => { console.error(error.stack || String(error)); process.exitCode = 1; });
