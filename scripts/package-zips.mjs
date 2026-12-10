#!/usr/bin/env node
// Builds one zip per skill in dist/, with the skill folder at the zip root (rea-seo.zip -> rea-seo/SKILL.md).
// Usage: node scripts/package-zips.mjs [skill-name ...]
// Needs the `zip` command (macOS, Linux and GitHub runners have it).
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { ROOT, readCatalog } from "./lib.mjs";

const only = process.argv.slice(2);
const dist = path.join(ROOT, "dist");
fs.mkdirSync(dist, { recursive: true });

const skills = readCatalog().entries.filter((e) => e.type === "skill" && (!only.length || only.includes(e.name)));
if (only.length && skills.length !== only.length) {
  const known = new Set(skills.map((s) => s.name));
  console.error(`unknown skill: ${only.filter((n) => !known.has(n)).join(", ")}`);
  process.exit(1);
}

for (const s of skills) {
  const out = path.join(dist, `${s.name}.zip`);
  fs.rmSync(out, { force: true });
  execFileSync("zip", ["-qr", "-X", out, s.name, "-x", "*.DS_Store", "*__pycache__*", "*.pyc", "*/.env", "*/node_modules/*"], {
    cwd: path.join(ROOT, path.dirname(s.path)),
  });
  console.log(path.relative(ROOT, out));
}
console.log(`${skills.length} zips in dist/`);
