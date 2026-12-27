import { readFileSync, existsSync } from 'node:fs';
import { resolve } from 'node:path';

const root = resolve(import.meta.dirname, '..');
const html = readFileSync(resolve(root, 'index.html'), 'utf8');
const js = readFileSync(resolve(root, 'src/main.js'), 'utf8');
const css = readFileSync(resolve(root, 'src/style.css'), 'utf8');
const required = [
  ['HTML main', /<main[\s>]/.test(html)],
  ['destination footer', /class="landing-footer"/.test(html)],
  ['WebGL canvas', /id="space-canvas"/.test(html)],
  ['Three.js import', /from 'three'/.test(js)],
  ['ScrollTrigger', /ScrollTrigger/.test(js)],
  ['reduced motion', /prefers-reduced-motion/.test(css)],
  ['unverified destination warning', /PLACEHOLDER DATA/.test(html)],
  ['no Emergent references', !/emergent/i.test(html + js + css)]
];
let failed = false;
for (const [label, ok] of required) {
  console.log((ok ? 'PASS' : 'FAIL') + '  ' + label);
  if (!ok) failed = true;
}
if (!existsSync(resolve(root, 'package.json'))) {
  console.error('FAIL  package.json missing');
  failed = true;
}
if (failed) process.exit(1);
console.log('PASS  Orbit → Karaj source smoke check');
