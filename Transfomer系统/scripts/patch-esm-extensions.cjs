/*
  Post-build patcher: add ".js" extensions to relative ESM imports in dist/
  This makes the ESM output loadable directly in browsers without a bundler.
*/

const fs = require('fs');
const path = require('path');

const DIST_DIR = path.resolve(__dirname, '..', 'dist');

/**
 * Add .js extension to relative import/export specifiers that lack an extension.
 */
function patchFile(filePath) {
  let code = fs.readFileSync(filePath, 'utf8');

  // Regex targets:
  //   import ... from './foo'
  //   import('./foo') dynamic
  //   export ... from './foo'
  // We only add .js when the specifier:
  //   - starts with ./ or ../
  //   - does NOT already end with an extension like .js, .mjs, .cjs, .json
  const patterns = [
    // import ... from '...'
    /(import\s+[^'"\n]+?from\s*['"])((?:\.\.?\/)[^'"\n]+?)(['"])/g,
    // export ... from '...'
    /(export\s+[^'"\n]*?from\s*['"])((?:\.\.?\/)[^'"\n]+?)(['"])/g,
    // dynamic import('...')
    /(import\(\s*['"])((?:\.\.?\/)[^'"\n]+?)(['"]\s*\))/g,
  ];

  function needsJsExt(spec) {
    return !/\.(?:js|mjs|cjs|json|wasm)$/.test(spec);
  }

  for (const re of patterns) {
    code = code.replace(re, (m, p1, spec, p3) => {
      if (needsJsExt(spec)) return `${p1}${spec}.js${p3}`;
      return m;
    });
  }

  fs.writeFileSync(filePath, code, 'utf8');
}

function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walk(full);
    } else if (entry.isFile() && entry.name.endsWith('.js')) {
      patchFile(full);
    }
  }
}

if (!fs.existsSync(DIST_DIR)) {
  console.error(`[patch-esm-extensions] dist directory not found: ${DIST_DIR}`);
  process.exit(1);
}

walk(DIST_DIR);
console.log('[patch-esm-extensions] Patched ESM import extensions in dist/.');

