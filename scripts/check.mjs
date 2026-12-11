#!/usr/bin/env node
// Repo checks. Run before every commit and in CI: node scripts/check.mjs
// 1. Skill layout and frontmatter (name, description, name = folder, unique names).
// 2. catalog.json matches the skill folders, and packs list real skills.
// 3. Every skill has a README (install command, licence, AI Ranking footer) and a LICENSE.
// 4. Shared runtime copies are in sync and the README tables are current.
// 5. No secrets, machine paths, em dashes or junk files.
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { ROOT, readCatalog, findSkillFiles, frontmatter, listFiles } from "./lib.mjs";
import { syncProblems } from "./sync-shared.mjs";
import { render } from "./build-readme-tables.mjs";

const errors = [];
const err = (msg) => errors.push(msg);
const rel = (p) => path.relative(ROOT, p);

const catalog = readCatalog();
const SILOS = new Set(catalog.silos);
const NAME_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/;

// 1. layout and frontmatter
const names = new Map();
const skillDirs = [];
for (const file of findSkillFiles()) {
  const parts = file.split(path.sep);
  if (parts.length !== 4 || parts[0] !== "skills" || parts[3] !== "SKILL.md") {
    err(`${file}: SKILL.md must sit at skills/<silo>/<skill-name>/SKILL.md (never at the root, in a silo folder or in a pack parent)`);
    continue;
  }
  const [, silo, folder] = parts;
  if (!SILOS.has(silo)) err(`${file}: unknown silo "${silo}" (allowed: ${[...SILOS].join(", ")})`);
  const raw = fs.readFileSync(path.join(ROOT, file), "utf8");
  const fm = frontmatter(raw);
  // Plain YAML scalars may not contain ": " or " #" (a parse error or a silently cut description).
  for (const line of (raw.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] || "").split(/\r?\n/)) {
    const m = line.match(/^([A-Za-z0-9_-]+):\s+(.+)$/);
    if (m && !/^["'>|\[{]/.test(m[2]) && (/: /.test(m[2]) || / #/.test(m[2]) || /:$/.test(m[2]))) err(`${file}: frontmatter "${m[1]}" needs quotes (it contains ": " or " #")`);
  }
  if (!fm) { err(`${file}: missing YAML frontmatter`); continue; }
  if (!fm.name) err(`${file}: frontmatter has no name`);
  if (!fm.description) err(`${file}: frontmatter has no description`);
  if (fm.name && fm.name !== folder) err(`${file}: name "${fm.name}" does not match folder "${folder}"`);
  if (fm.name && (!NAME_RE.test(fm.name) || fm.name.length > 64)) err(`${file}: name "${fm.name}" must be lowercase kebab-case, 64 characters or fewer`);
  if (fm.description && fm.description.length > 1024) err(`${file}: description is ${fm.description.length} characters (max 1024)`);
  if (names.has(folder)) err(`${file}: skill name "${folder}" is also used by ${names.get(folder)}`);
  names.set(folder, file);
  skillDirs.push({ silo, name: folder, dir: path.join(ROOT, "skills", silo, folder) });
}

// 2. catalog
const entries = catalog.entries;
const seen = new Map();
for (const e of entries) {
  const key = `${e.type}:${e.name}`;
  if (seen.has(key)) err(`catalog.json: duplicate ${e.type} entry "${e.name}"`);
  seen.set(key, e);
  for (const f of ["name", "type", "silo", "summary", "installCommand"]) if (!e[f]) err(`catalog.json: ${key} has no ${f}`);
  if (!["skill", "pack", "external"].includes(e.type)) err(`catalog.json: ${e.name} has unknown type "${e.type}"`);
  if (!SILOS.has(e.silo)) err(`catalog.json: ${key} has unknown silo "${e.silo}"`);
}
const catSkills = new Map(entries.filter((e) => e.type === "skill").map((e) => [e.name, e]));
for (const s of skillDirs) {
  const e = catSkills.get(s.name);
  if (!e) { err(`catalog.json: no entry for skills/${s.silo}/${s.name}`); continue; }
  if (e.silo !== s.silo) err(`catalog.json: ${s.name} silo is "${e.silo}" but the folder is in "${s.silo}"`);
  if (e.path !== `skills/${s.silo}/${s.name}`) err(`catalog.json: ${s.name} path is "${e.path}", expected skills/${s.silo}/${s.name}`);
  if (e.installCommand !== `npx skills add NicoSKOOL/seo-skills --skill ${s.name}`) err(`catalog.json: ${s.name} install command is wrong`);
  if (!Array.isArray(e.dataTools) || !e.dataTools.length) err(`catalog.json: ${s.name} has no dataTools`);
  if (e.pack && !seen.has(`pack:${e.pack}`)) err(`catalog.json: ${s.name} names unknown pack "${e.pack}"`);
}
for (const name of catSkills.keys()) if (!names.has(name)) err(`catalog.json: skill "${name}" has no folder`);
for (const p of entries.filter((e) => e.type === "pack")) {
  if (!fs.existsSync(path.join(ROOT, p.path || ""))) err(`catalog.json: pack ${p.name} doc ${p.path} is missing`);
  for (const m of p.skills || []) if (!catSkills.has(m)) err(`catalog.json: pack ${p.name} lists unknown skill "${m}"`);
  const want = "npx skills add NicoSKOOL/seo-skills " + (p.skills || []).map((m) => `--skill ${m}`).join(" ");
  if (p.installCommand !== want) err(`catalog.json: pack ${p.name} install command does not match its skills`);
}
for (const x of entries.filter((e) => e.type === "external")) {
  if (!/^https:\/\/github\.com\//.test(x.url || "")) err(`catalog.json: external ${x.name} needs a GitHub url`);
  if (x.path) err(`catalog.json: external ${x.name} must not have a path in this repo`);
}

// 3. per-skill files
const FOOTER = ["skool.com/ai-ranking-free", "skool.com/ai-ranking)", "datawiseseo.com", "Built by [Nico Gorrono]"];
for (const s of skillDirs) {
  const readme = path.join(s.dir, "README.md");
  if (!fs.existsSync(readme)) { err(`${rel(s.dir)}: no README.md`); }
  else {
    const t = fs.readFileSync(readme, "utf8");
    if (!t.includes(`npx skills add NicoSKOOL/seo-skills --skill ${s.name}`)) err(`${rel(readme)}: no install command for ${s.name}`);
    for (const f of FOOTER) if (!t.includes(f)) err(`${rel(readme)}: footer is missing "${f}"`);
    if (!/^## License\s*\n+MIT/m.test(t)) err(`${rel(readme)}: needs a "## License" section that says MIT`);
    for (const u of t.match(/https?:\/\/app\.dataforseo\.com[^\s)>\]]*/g) || []) if (!u.includes("aff=781fd796-48e7-4b81-a3d0-b4489fef613f")) err(`${rel(readme)}: DataForSEO link without the affiliate code (${u})`);
    for (const u of t.match(/https?:\/\/(www\.)?windsor\.ai[^\s)>\]]*/g) || []) if (!u.includes("fpr=ai_ranking")) err(`${rel(readme)}: Windsor link without the affiliate code (${u})`);
  }
  const lic = path.join(s.dir, "LICENSE");
  if (!fs.existsSync(lic)) err(`${rel(s.dir)}: no LICENSE`);
  else if (!/MIT License[\s\S]*Copyright \(c\) 2026 Nicolas Gorrono \/ AI Ranking/.test(fs.readFileSync(lic, "utf8"))) err(`${rel(lic)}: must be MIT with "Copyright (c) 2026 Nicolas Gorrono / AI Ranking"`);
}

// 4. generated content
for (const p of syncProblems()) err(p);
const readmePath = path.join(ROOT, "README.md");
try {
  const cur = fs.readFileSync(readmePath, "utf8");
  if (render(cur, catalog) !== cur) err("README.md: skill tables are out of date (run node scripts/build-readme-tables.mjs)");
} catch (e) { err(`README.md: ${e.message}`); }

// 5. content scan
const TEXT = /\.(md|txt|py|mjs|js|cjs|ts|tsx|json|ya?ml|sh|html|css|toml|example|template|csv|svg|astro|plist)$|^(LICENSE|\.gitignore|\.env\.example)$/;
const JUNK = [/(^|\/)\.env$/, /(^|\/)\.DS_Store$/, /\.zip$/, /(^|\/)node_modules\//, /(^|\/)__pycache__\//, /\.pyc$/, /(^|\/)outputs?\/(?!\.gitkeep)/];
const SECRETS = [
  [/AIza[0-9A-Za-z_-]{30,}/, "Google API key"],
  [/\bsk-(?!or-YOUR|YOUR|xxx|\.\.\.)[A-Za-z0-9_-]{20,}/, "sk- API key"],
  [/\bghp_[A-Za-z0-9]{30,}/, "GitHub token"],
  [/\bxox[abposr]-[A-Za-z0-9-]{10,}/, "Slack token"],
  [/Bearer\s+(?!\$|\{|<|YOUR|\[|`|\.\.\.|token\b|TOKEN\b|\$\{)[A-Za-z0-9._~+/-]{24,}/, "Bearer token"],
  [/\b(password|passwd|pwd)\s*[:=]\s*["'](?!your|YOUR|<|\$|xxx|changeme|password)[^"'\s]{6,}["']/i, "hard-coded password"],
];
const ALLOW_EM_DASH = new Set([]); // third-party files that must keep an em dash, as repo-relative paths
// Files git would commit (tracked plus untracked, minus .gitignore); falls back to a full walk outside git.
function repoFiles() {
  try {
    const out = execFileSync("git", ["ls-files", "-co", "--exclude-standard", "-z"], { cwd: ROOT, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] });
    return out.split("\0").filter(Boolean).map((f) => path.join(ROOT, f)).filter((f) => fs.existsSync(f));
  } catch {
    return listFiles(ROOT);
  }
}
for (const file of repoFiles()) {
  const r = rel(file).split(path.sep).join("/");
  if (JUNK.some((re) => re.test(r))) { err(`${r}: file must not be committed`); continue; }
  if (!TEXT.test(path.basename(file))) continue;
  const text = fs.readFileSync(file, "utf8");
  if (r === "scripts/check.mjs") continue; // holds the patterns themselves
  for (const [re, label] of SECRETS) {
    const m = text.match(re);
    if (m) err(`${r}: looks like a ${label} ("${m[0].slice(0, 12)}...")`);
  }
  if (/\/Users\/[A-Za-z]/.test(text)) err(`${r}: contains a /Users/ machine path`);
  if (text.includes("—") && !ALLOW_EM_DASH.has(r)) {
    const line = text.split("\n").findIndex((l) => l.includes("—")) + 1;
    err(`${r}:${line}: em dash (use a colon, comma, parentheses or a new sentence)`);
  }
}

if (errors.length) {
  for (const e of errors) console.error(`x ${e}`);
  console.error(`\n${errors.length} problem(s) found.`);
  process.exit(1);
}
const packs = entries.filter((e) => e.type === "pack").length;
const ext = entries.filter((e) => e.type === "external").length;
console.log(`ok: ${skillDirs.length} skills in ${new Set(skillDirs.map((s) => s.silo)).size} silos, ${packs} packs, ${ext} external listings. Frontmatter, catalog, READMEs, licences, shared copies and content scan all pass.`);
