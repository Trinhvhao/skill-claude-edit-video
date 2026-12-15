// Tự lấy minh họa THẬT cho style split-host: số liệu GitHub, ảnh chụp trang, quay cuộn, quay thao tác bấm.
// Chạy (trong thư mục dự án):  node tools/capture.mjs shots.json assets
// shots.json: [{ "type": ..., "name": ..., ... }]
//   github : { repo: "owner/name" }                          -> facts.<name> = { stars, forks, license, description, latest, fetched }
//   shot   : { url, marks?: { key: "css selector" | { text: "Star" } }, scrollTo? } -> <name>.png + facts.<name>.marks.key = {x,y,w,h,text} (CSS px trong khung 1280x860)
//   scroll : { url, dy: 1600, sec: 4.5, startY?: 0 }          -> <name>.mp4 (30 fps, chụp từng khung)
//   click  : { url, target: "css selector" | { text: "Releases" }, waitUrl?: "regex", after?: { dy, sec } } -> <name>.mp4
// Mọi ảnh là khung 1280x860 CSS px, DPR 1.5 (ra 1920x1290), theme sáng.
// Trang cần đăng nhập (Instagram, X, Facebook…) không chụp được; chỉ dùng trang công khai.
import { createRequire } from "node:module";
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { join, resolve } from "node:path";

const LA = process.env.LOCALAPPDATA;
// puppeteer-core có sẵn trong cache npx của HyperFrames; Chromium lấy của Playwright.
function findPuppeteer() {
  const base = join(LA, "npm-cache/_npx");
  for (const d of readdirSync(base)) {
    const p = join(base, d, "node_modules/puppeteer-core/package.json");
    if (existsSync(p)) return createRequire(p)("puppeteer-core");
  }
  throw new Error("Không thấy puppeteer-core. Chạy một lệnh hyperframes (vd. check) một lần để npx tải về.");
}
function findChrome() {
  const base = join(LA, "ms-playwright");
  const dirs = existsSync(base) ? readdirSync(base).filter((d) => /^chromium-\d+$/.test(d)).sort().reverse() : [];
  for (const d of dirs) {
    const p = join(base, d, "chrome-win64/chrome.exe");
    if (existsSync(p)) return p;
  }
  throw new Error("Không thấy Chromium trong %LOCALAPPDATA%/ms-playwright.");
}
function findFfmpeg() {
  // walk up from cwd and from this file looking for <ROOT>/tools/runtime/bin/ffmpeg.exe; else rely on PATH
  const starts = [process.cwd(), new URL(".", import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, "$1")];
  for (const s of starts) {
    let d = resolve(s);
    for (;;) {
      const p = join(d, "tools", "runtime", "bin", "ffmpeg.exe");
      if (existsSync(p)) return p;
      const up = resolve(d, "..");
      if (up === d) break;
      d = up;
    }
  }
  return "ffmpeg";
}
const FFMPEG = findFfmpeg();
const FPS = 30;
const [jobsFile, outArg] = process.argv.slice(2);
if (!jobsFile || !outArg) { console.error("node tools/capture.mjs shots.json <outDir>"); process.exit(1); }
const out = resolve(outArg);
mkdirSync(out, { recursive: true });
const jobs = JSON.parse(readFileSync(jobsFile, "utf-8"));
const factsPath = join(out, "facts.json");
const facts = existsSync(factsPath) ? JSON.parse(readFileSync(factsPath, "utf-8")) : {};
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const ease = (k) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);

// Con trỏ nhìn thấy được (headless không vẽ con trỏ), theo đúng vị trí chuột thật, giữ qua lần chuyển trang.
const CURSOR = `addEventListener('DOMContentLoaded', () => {
  if (!sessionStorage.__wantCursor) return;
  const c = document.createElement('div'); c.id='__cur';
  c.style.cssText='position:fixed;z-index:2147483647;left:0;top:0;width:30px;height:30px;pointer-events:none;transform:translate(-3px,-2px)';
  c.innerHTML='<svg width="30" height="30" viewBox="0 0 24 24"><path d="M3 2l7 19 2.6-7.6L20 11z" fill="#111" stroke="#fff" stroke-width="1.6"/></svg>';
  document.documentElement.appendChild(c);
  const p = JSON.parse(sessionStorage.__cur || '[640,420]'); c.style.left=p[0]+'px'; c.style.top=p[1]+'px';
  addEventListener('mousemove', e => { c.style.left=e.clientX+'px'; c.style.top=e.clientY+'px'; sessionStorage.__cur=JSON.stringify([e.clientX,e.clientY]); }, true);
  addEventListener('mousedown', () => c.style.transform='translate(-3px,-2px) scale(.8)', true);
  addEventListener('mouseup', () => c.style.transform='translate(-3px,-2px)', true);
});`;

const puppeteer = findPuppeteer();
const browser = await puppeteer.launch({ executablePath: findChrome(), headless: true, args: ["--lang=en-US"] });
const page = await browser.newPage();
await page.setViewport({ width: 1280, height: 860, deviceScaleFactor: 1.5 });
await page.emulateMediaFeatures([{ name: "prefers-color-scheme", value: "light" }]);
await page.evaluateOnNewDocument(CURSOR);

let seq = 0, seqDir = "";
const startClip = (name) => { seq = 0; seqDir = join(out, "_" + name); rmSync(seqDir, { recursive: true, force: true }); mkdirSync(seqDir, { recursive: true }); };
const shot = () => page.screenshot({ path: join(seqDir, String(seq++).padStart(4, "0") + ".jpg"), type: "jpeg", quality: 92 });
async function hold(sec) { for (let i = 0; i < Math.round(sec * FPS); i++) await shot(); }
async function scrollClip(dy, sec) {
  const y0 = await page.evaluate(() => scrollY), n = Math.round(sec * FPS);
  for (let i = 1; i <= n; i++) { await page.evaluate((y) => scrollTo(0, y), y0 + dy * ease(i / n)); await shot(); }
}
async function moveClip(a, b, sec) {
  const n = Math.round(sec * FPS);
  for (let i = 1; i <= n; i++) { const e = ease(i / n); await page.mouse.move(a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e); await shot(); }
}
function encode(name) {
  const r = spawnSync(FFMPEG, ["-v", "error", "-y", "-framerate", String(FPS), "-i", join(seqDir, "%04d.jpg"), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", join(out, name + ".mp4")]);
  if (r.status) throw new Error(String(r.stderr));
  rmSync(seqDir, { recursive: true });
}
async function open(url, cursor = false) {
  await page.goto(url, { waitUntil: "networkidle2", timeout: 90000 });
  await page.evaluate((c) => { if (c) sessionStorage.__wantCursor = "1"; else delete sessionStorage.__wantCursor; }, cursor);
  if (cursor) await page.reload({ waitUntil: "networkidle2" });
  else await page.evaluate(() => document.getElementById("__cur")?.remove());
  await sleep(900);
}
// Tìm phần tử theo CSS selector, hoặc { text: "Star" } = phần tử nhìn thấy nhỏ nhất (a/button) có chữ bắt đầu bằng text.
async function box(spec) {
  return page.evaluate((spec) => {
    let el;
    if (typeof spec === "string") el = document.querySelector(spec);
    else {
      const all = [...document.querySelectorAll("a,button,[role=button],summary,span")]
        .filter((e) => e.getClientRects().length && e.textContent.trim().replace(/\s+/g, " ").startsWith(spec.text));
      all.sort((a, b) => { const A = a.getBoundingClientRect(), B = b.getBoundingClientRect(); return A.width * A.height - B.width * B.height; });
      el = spec.pick === "largest" ? all.at(-1) : all.find((e) => e.matches("a,button,[role=button],summary")) || all[0];
    }
    if (!el) return null;
    const b = el.getBoundingClientRect();
    return { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height), text: el.textContent.trim().replace(/\s+/g, " ").slice(0, 80) };
  }, spec);
}

for (const j of jobs) {
  console.log(`- ${j.type} ${j.name}`);
  if (j.type === "github") {
    const api = (p) => fetch(`https://api.github.com/repos/${j.repo}${p}`, { headers: { "User-Agent": "split-host-capture" } }).then((r) => r.json());
    const r = await api("");
    const rel = await api("/releases/latest").catch(() => ({}));
    facts[j.name] = { repo: j.repo, stars: r.stargazers_count, forks: r.forks_count, license: r.license?.spdx_id, description: r.description, latest: rel?.tag_name, fetched: new Date().toISOString().slice(0, 10) };
  } else if (j.type === "shot") {
    await open(j.url);
    if (j.scrollTo) await page.evaluate((y) => scrollTo(0, y), j.scrollTo);
    await sleep(300);
    const marks = {};
    for (const [k, sel] of Object.entries(j.marks || {})) marks[k] = await box(sel);
    await page.screenshot({ path: join(out, j.name + ".png") });
    facts[j.name] = { url: j.url, marks };
  } else if (j.type === "scroll") {
    await open(j.url);
    if (j.startY) await page.evaluate((y) => scrollTo(0, y), j.startY);
    startClip(j.name); await hold(0.5); await scrollClip(j.dy ?? 1600, j.sec ?? 4.5); await hold(0.5); encode(j.name);
    facts[j.name] = { url: j.url, sec: (j.sec ?? 4.5) + 1 };
  } else if (j.type === "click") {
    await open(j.url, true);
    const pt = await page.evaluate((t) => {
      const el = typeof t === "string" ? document.querySelector(t)
        : [...document.querySelectorAll("a,button,[role=button],summary")].find((e) => e.getClientRects().length && e.textContent.trim().startsWith(t.text));
      if (!el) return null;
      el.scrollIntoView({ block: "center", behavior: "instant" });
      const b = el.getBoundingClientRect();
      return { x: b.x + Math.min(40, b.width / 2), y: b.y + b.height / 2 };
    }, j.target);
    if (!pt) throw new Error(`click ${j.name}: không thấy mục tiêu ${JSON.stringify(j.target)}`);
    const from = [Math.max(80, pt.x - 420), Math.min(780, pt.y + 120)];
    await page.mouse.move(...from); await sleep(300);
    startClip(j.name);
    await hold(0.4); await moveClip(from, [pt.x, pt.y], 1.3); await hold(0.3);
    const before = page.url();
    await page.mouse.down(); await shot(); await shot(); await page.mouse.up();
    // Nhiều trang chuyển kiểu SPA (GitHub): chờ URL đổi thay vì chờ navigation.
    await page.waitForFunction((re, b) => (re ? new RegExp(re).test(location.href) : location.href !== b), { timeout: 30000 }, j.waitUrl || null, before).catch(() => {});
    await page.waitForNetworkIdle({ idleTime: 500, timeout: 30000 }).catch(() => {});
    await sleep(500);
    await hold(0.8);
    if (j.after) await scrollClip(j.after.dy ?? 300, j.after.sec ?? 1.4);
    await hold(0.8);
    encode(j.name);
    facts[j.name] = { url: j.url, landed: page.url() };
  }
  writeFileSync(factsPath, JSON.stringify(facts, null, 2));
}
await browser.close();
console.log(JSON.stringify(facts, null, 2));
