// Run with: node test-runtime-regressions.js
// Security: parse PR-controlled JavaScript only; never execute app or catalog scripts in Node.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = __dirname;

function inlineScript(html, label) {
  const scripts = [...html.matchAll(/<script>\s*([\s\S]*?)\s*<\/script>/g)];
  assert.equal(scripts.length, 1, label + ': expected exactly one executable inline script');
  return scripts[0][1];
}
function checkSyntax(file) {
  const html = fs.readFileSync(file, 'utf8');
  const script = inlineScript(html, file);
  // Compilation checks syntax without running code or exposing host objects to it.
  new vm.Script(script, { filename: file });
  return html;
}

for (let i = 1; i <= 16; i++) {
  const file = path.join(root, 'apps', 'zapia', `ZM${String(i).padStart(3, '0')}.html`);
  const html = checkSyntax(file);
  assert.match(html, /<html lang="en">/, file + ': language metadata');
  assert.match(html, /localStorage/, file + ': local storage integration');
}
console.log('PASS: 16 Zapia app scripts parse; no app script was executed.');

for (let i = 1; i <= 20; i++) {
  const file = path.join(root, 'apps', 'wabi', `WB${String(i).padStart(3, '0')}.html`);
  const html = checkSyntax(file);
  assert.match(html, /<html lang="en">/, file + ': language metadata');
  assert.match(html, /localStorage/, file + ': local storage integration');
}
console.log('PASS: 20 Wabi checklist app scripts parse; no app script was executed.');

{
  const file = path.join(root, 'apps', 'wabi', 'WB021.html');
  const html = checkSyntax(file);
  for (const id of ['memory-date', 'guidance-date', 'goals-date', 'export-date', 'checker', 'clear', 'result']) {
    assert.match(html, new RegExp('id="' + id + '"'), 'WB021 missing element ' + id);
  }
  for (const phrase of ['Incomplete. Missing:', 'Stale.', 'Ambiguous.', 'Fresh.', 'Saved dates cleared']) {
    assert.ok(html.includes(phrase), 'WB021 missing expected state text: ' + phrase);
  }
}
console.log('PASS: WB021 syntax and freshness-state UI contract; script not executed.');

{
  const file = path.join(root, 'index.html');
  checkSyntax(file);
}
console.log('PASS: catalog inline script parses; script not executed.');
console.log('NOTE: these are syntax and static-contract checks, not browser/runtime certification.');
