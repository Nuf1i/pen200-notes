// Usage: node scripts/check-i18n.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const htmlPath = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'index.html');
const html = fs.readFileSync(htmlPath, 'utf8');

function extractObjectLiteral(src, varName) {
  const re = new RegExp(String.raw`(?:var|const|let)\s+${varName}\s*=\s*`);
  const m = src.match(re);
  if (!m) throw new Error(`Could not find ${varName} in ${path.basename(htmlPath)}`);
  const start = m.index + m[0].length;
  if (src[start] !== '{') throw new Error(`${varName} does not start with {`);
  let depth = 0;
  let inStr = false;
  let escape = false;
  let quote = '';
  for (let i = start; i < src.length; i++) {
    const c = src[i];
    if (inStr) {
      if (escape) {
        escape = false;
        continue;
      }
      if (c === '\\') {
        escape = true;
        continue;
      }
      if (c === quote) inStr = false;
      continue;
    }
    if (c === '"' || c === "'") {
      inStr = true;
      quote = c;
      continue;
    }
    if (c === '{') depth++;
    else if (c === '}') {
      depth--;
      if (depth === 0) return src.slice(start, i + 1);
    }
  }
  throw new Error(`Unbalanced braces in ${varName}`);
}

function parseJsonObject(literal, name) {
  try {
    return JSON.parse(literal);
  } catch (err) {
    throw new Error(`Failed to JSON.parse ${name}: ${err.message}`);
  }
}

function parseJsSubs(literal, name) {
  // { ar:[[id,label],...], en:[[id,label],...] } — unquoted keys
  const jsonish = literal.replace(/(^|[,{\s])(ar|en)\s*:/g, '$1"$2":');
  try {
    return JSON.parse(jsonish);
  } catch (err) {
    throw new Error(`Failed to parse ${name}: ${err.message}`);
  }
}

function navIds(side, name, lang) {
  if (!Array.isArray(side)) {
    throw new Error(`${name}.${lang} is not an array`);
  }
  const ids = [];
  for (const entry of side) {
    if (!Array.isArray(entry) || typeof entry[0] !== 'string') {
      throw new Error(`${name}.${lang} has a malformed entry: ${JSON.stringify(entry)}`);
    }
    ids.push(entry[0]);
  }
  return ids;
}

function diffKeys(aKeys, bKeys) {
  const a = new Set(aKeys);
  const b = new Set(bKeys);
  return {
    onlyA: [...a].filter((k) => !b.has(k)).sort(),
    onlyB: [...b].filter((k) => !a.has(k)).sort(),
  };
}

const issues = [];

function reportObject(name, arKeys, enKeys) {
  const { onlyA, onlyB } = diffKeys(arKeys, enKeys);
  console.log(`== ${name}`);
  console.log(`  ar: ${arKeys.length}`);
  console.log(`  en: ${enKeys.length}`);
  if (onlyA.length) {
    console.log(`  missing in en (${onlyA.length}):`);
    for (const k of onlyA) console.log(`    - ${k}`);
    issues.push(`${name}: ${onlyA.length} key(s) missing in en`);
  }
  if (onlyB.length) {
    console.log(`  missing in ar (${onlyB.length}):`);
    for (const k of onlyB) console.log(`    - ${k}`);
    issues.push(`${name}: ${onlyB.length} key(s) missing in ar`);
  }
  if (!onlyA.length && !onlyB.length && arKeys.length === enKeys.length) {
    console.log('  parity: ok');
  } else if (!onlyA.length && !onlyB.length && arKeys.length !== enKeys.length) {
    console.log('  parity: same key set, but counts differ (duplicate keys?)');
    issues.push(`${name}: key counts differ (duplicates?)`);
  }
}

const i18n = parseJsonObject(extractObjectLiteral(html, 'I18N'), 'I18N');
if (!i18n.ar || !i18n.en) throw new Error('I18N is missing ar or en');
reportObject('I18N', Object.keys(i18n.ar), Object.keys(i18n.en));

for (const name of ['M18_SUBS_I18N', 'SCENARIOS_SUBS_I18N', 'SUMMARIES_SUBS_I18N', 'LABS_SUBS_I18N']) {
  const obj = parseJsSubs(extractObjectLiteral(html, name), name);
  reportObject(name, navIds(obj.ar, name, 'ar'), navIds(obj.en, name, 'en'));
}

const i18nKeys = new Set([...Object.keys(i18n.ar), ...Object.keys(i18n.en)]);
const used = [...html.matchAll(/\bdata-i18n="([^"]+)"/g)].map((m) => m[1]);
const uniqueUsed = [...new Set(used)];
const unresolved = uniqueUsed.filter((k) => !i18nKeys.has(k)).sort();

console.log('== data-i18n attributes');
console.log(`  used: ${uniqueUsed.length} unique (${used.length} total)`);
if (unresolved.length) {
  console.log(`  no matching I18N key (${unresolved.length}):`);
  for (const k of unresolved) console.log(`    - ${k}`);
  issues.push(`data-i18n: ${unresolved.length} unresolved key(s)`);
} else {
  console.log('  unresolved: none');
}

if (issues.length) {
  console.log('');
  console.log('FAIL');
  for (const line of issues) console.log(`  - ${line}`);
  process.exit(1);
}

console.log('');
console.log('OK: all objects in parity; all data-i18n keys resolve.');
