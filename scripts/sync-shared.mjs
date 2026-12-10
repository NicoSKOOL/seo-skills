#!/usr/bin/env node
// Copies shared runtime files into the skill folders that use them.
// Source of truth: shared/<pack>/manifest.json. Run with --check to verify the copies match.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const CHECK = process.argv.includes("--check");

function walk(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(p));
    else if (e.name !== ".DS_Store") out.push(p);
  }
  return out;
}

// A script plus every local module it imports, as paths relative to the scripts folder.
function closure(scriptsDir, entry, seen = new Set()) {
  if (seen.has(entry)) return seen;
  seen.add(entry);
  const src = fs.readFileSync(path.join(scriptsDir, entry), "utf8");
  for (const m of src.matchAll(/from\s+["'](\.\/[^"']+)["']/g)) {
    closure(scriptsDir, path.normalize(path.join(path.dirname(entry), m[1])), seen);
  }
  return seen;
}

export function expectedFiles(root = ROOT) {
  const files = new Map(); // destination -> source
  const sharedDir = path.join(root, "shared");
  if (!fs.existsSync(sharedDir)) return files;
  for (const pack of fs.readdirSync(sharedDir)) {
    const manifestPath = path.join(sharedDir, pack, "manifest.json");
    if (!fs.existsSync(manifestPath)) continue;
    const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
    const scriptsDir = path.join(sharedDir, pack, "scripts");
    for (const [skill, spec] of Object.entries(manifest.skills)) {
      const skillDir = path.join(root, "skills", manifest.silo, skill);
      const set = new Set();
      for (const s of spec.scripts) closure(scriptsDir, s, set);
      for (const rel of set) files.set(path.join(skillDir, "scripts", rel), path.join(scriptsDir, rel));
      for (const t of spec.templates) {
        const tdir = path.join(sharedDir, pack, "templates", t);
        for (const f of walk(tdir)) files.set(path.join(skillDir, "templates", t, path.relative(tdir, f)), f);
      }
    }
  }
  return files;
}

export function syncProblems(root = ROOT) {
  const problems = [];
  for (const [dst, src] of expectedFiles(root)) {
    if (!fs.existsSync(dst)) problems.push(`missing generated copy: ${path.relative(root, dst)}`);
    else if (!fs.readFileSync(dst).equals(fs.readFileSync(src))) problems.push(`out of date: ${path.relative(root, dst)} (run node scripts/sync-shared.mjs)`);
  }
  return problems;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  if (CHECK) {
    const problems = syncProblems();
    for (const p of problems) console.error(p);
    process.exit(problems.length ? 1 : 0);
  }
  let n = 0;
  for (const [dst, src] of expectedFiles()) {
    fs.mkdirSync(path.dirname(dst), { recursive: true });
    fs.copyFileSync(src, dst);
    n++;
  }
  console.log(`copied ${n} shared files`);
}
