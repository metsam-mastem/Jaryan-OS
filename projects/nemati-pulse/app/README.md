# PULSE Prototype — Local Run

## Run
Open `index.html` in a modern browser. The prototype uses browser ES modules and no third-party packages. If your browser blocks local module imports from `file://`, run a local static server from this folder, for example:

```bash
python -m http.server 8080
```

Then open `http://localhost:8080`.

## Tests
Node.js 20+ is recommended.

```bash
npm test
node --check app.js
node --check route-engine.mjs
```

The test suite covers route differences, signage routing, compatibility warnings and quality-gate definitions.

## Scope
All values are synthetic. The app does not create real orders, calculate prices, reserve inventory, allocate machines, control equipment or approve production.
