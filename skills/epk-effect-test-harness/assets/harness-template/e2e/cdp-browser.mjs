import crypto from "node:crypto";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { spawn } from "node:child_process";

export const DEFAULT_EDGE = process.env.DANCE_MOVES_EDGE || "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
export const delay = milliseconds => new Promise(resolve => setTimeout(resolve, milliseconds));
export const sha256 = value => crypto.createHash("sha256").update(value).digest("hex").toUpperCase();

async function waitForFile(file, timeout = 15000) {
  const deadline = Date.now() + timeout;
  while (Date.now() < deadline) {
    try { return await fs.readFile(file, "utf8"); }
    catch (error) { if (!["ENOENT", "EBUSY", "EPERM", "EACCES"].includes(error.code)) throw error; await delay(50); }
  }
  throw new Error(`Timed out waiting for ${file}`);
}

export class CdpClient {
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
    this.socket.onclose = () => {
      for (const pending of this.pending.values()) pending.reject(new Error("Browser DevTools connection closed"));
      this.pending.clear();
    };
    await new Promise((resolve, reject) => { this.socket.onopen = resolve; this.socket.onerror = reject; });
  }
  send(method, params = {}) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      try {
        this.socket.send(JSON.stringify({ id, method, params }));
      } catch (error) {
        this.pending.delete(id);
        reject(error);
      }
    });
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

export async function evaluate(client, expression) {
  const result = await client.send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
  if (result.exceptionDetails) throw new Error(result.exceptionDetails.exception?.description || result.exceptionDetails.text || "Browser evaluation failed");
  return result.result?.value;
}

export async function navigate(client, url, viewport, waitMilliseconds = 1800) {
  await client.send("Emulation.setDeviceMetricsOverride", {
    width: viewport.width, height: viewport.height, deviceScaleFactor: 1, mobile: false,
    screenWidth: viewport.width, screenHeight: viewport.height
  });
  const loaded = client.once("Page.loadEventFired", 30000);
  await client.send("Page.navigate", { url });
  await loaded;
  await delay(waitMilliseconds);
}

export async function withBrowser(callback, options = {}) {
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), "dance-moves-e2e-"));
  let browserStderr = "";
  const child = spawn(options.edge || DEFAULT_EDGE, [
    "--headless=new", "--disable-background-networking", "--disable-component-update", "--disable-default-apps",
    "--disable-extensions", "--disable-sync", "--inprivate", "--no-first-run", "--remote-debugging-port=0",
    `--user-data-dir=${profile}`, "about:blank"
  ], { stdio: ["ignore", "ignore", "pipe"], windowsHide: true });
  child.stderr?.on("data", chunk => {
    browserStderr = `${browserStderr}${chunk}`.slice(-20000);
  });
  let browserExit = null;
  child.on("exit", (code, signal) => { browserExit = { code, signal }; });
  let client;
  try {
    const activePort = (await waitForFile(path.join(profile, "DevToolsActivePort"))).trim().split(/\r?\n/);
    const created = await fetch(`http://127.0.0.1:${Number(activePort[0])}/json/new?${encodeURIComponent("about:blank")}`, { method: "PUT" });
    if (!created.ok) throw new Error(`Unable to create browser target: HTTP ${created.status}`);
    const target = await created.json();
    client = new CdpClient(target.webSocketDebuggerUrl);
    await client.connect();
    await Promise.all([
      client.send("Page.enable"), client.send("Runtime.enable"), client.send("Performance.enable"),
      client.send("Log.enable"), client.send("Network.enable")
    ]);
    try {
      return await callback(client);
    } catch (error) {
      if (/DevTools connection closed/i.test(String(error?.message || error)) && browserStderr.trim()) {
        throw new Error(`${error.message}\nEdge diagnostics:\n${browserStderr.slice(-4000)}`);
      }
      throw error;
    }
  } catch (error) {
    if (/DevTools connection closed/i.test(String(error?.message || error))) {
      const diagnostics = browserStderr.trim() ? `\nEdge diagnostics:\n${browserStderr.slice(-4000)}` : "";
      throw new Error(`${error.message}\nEdge exit: ${JSON.stringify(browserExit)}${diagnostics}`);
    }
    throw error;
  } finally {
    try { client?.close(); } catch {}
    try { child.kill(); } catch {}
    await delay(200);
    const resolved = path.resolve(profile);
    const temp = path.resolve(os.tmpdir());
    if (path.dirname(resolved).toLowerCase() === temp.toLowerCase() && path.basename(resolved).startsWith("dance-moves-e2e-")) {
      await fs.rm(resolved, { recursive: true, force: true });
    }
  }
}
