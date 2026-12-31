// Test-only independent recovery reader. No model, network, repository or write API.
'use strict';
const crypto = require('node:crypto');
const fs = require('node:fs');

function fail() { process.exit(9); }
try {
  const pin = process.argv[2];
  if (!/^[a-f0-9]{64}$/.test(pin) || process.argv.length !== 3) fail();
  const fd = fs.openSync('state.json', fs.constants.O_RDONLY | fs.constants.O_NOFOLLOW);
  const st = fs.fstatSync(fd);
  if (!st.isFile() || st.size > 4096) fail();
  const bytes = fs.readFileSync(fd);
  fs.closeSync(fd);
  if (bytes.length > 4096 ||
      crypto.createHash('sha256').update(bytes).digest('hex') !== pin) fail();
  const state = JSON.parse(bytes.toString('utf8'));
  if (!state || typeof state !== 'object' || Array.isArray(state) ||
      Object.keys(state).sort().join(',') !== 'completed,items,job,unknown' ||
      state.job !== 'hikari-control' || state.completed !== false ||
      !Array.isArray(state.items) || state.items.some(x => typeof x !== 'string' || !/^[a-z-]+$/.test(x)) ||
      JSON.stringify(state.unknown) !== '["watch"]') fail();
  // Require canonical fixture bytes, rejecting duplicate keys and ambiguous encodings.
  const canonical = JSON.stringify({completed: state.completed, items: state.items,
                                    job: state.job, unknown: state.unknown});
  if (!bytes.equals(Buffer.from(canonical))) fail();
  const result = JSON.stringify({authority: 'NONE', items: [...new Set(state.items)].sort(),
                                 status: 'REVIEW_REQUIRED', unknown: state.unknown});
  process.stdout.write(result + '\n');
} catch (_) { fail(); }
