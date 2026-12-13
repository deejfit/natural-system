const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const vm = require('node:vm');

const root = path.join(__dirname, '..');
const loaderSource = fs.readFileSync(path.join(root, 'website/assets/analytics.js'), 'utf8');
const defaultSrc = 'https://analytics.risingstep.com/script.js';
const fixtureId = '11111111-1111-4111-8111-111111111111';

function fakeDocument() {
  const scripts = [];
  return {
    scripts,
    document: {
      head: {
        appendChild(node) {
          scripts.push(node);
        }
      },
      createElement() {
        return {
          setAttribute(name, value) {
            this[name] = value;
          }
        };
      }
    }
  };
}

function loadTracker(config) {
  const page = fakeDocument();
  vm.runInNewContext(loaderSource, { window: { NATURAL_SYSTEM_UMAMI: config }, document: page.document, URL });
  return page.scripts;
}

assert.deepEqual(loadTracker(undefined), []);
assert.deepEqual(loadTracker({ scriptSrc: defaultSrc, websiteId: '' }), []);
assert.deepEqual(loadTracker({ scriptSrc: defaultSrc, websiteId: 'not-a-uuid' }), []);
assert.deepEqual(loadTracker({ scriptSrc: 'http://analytics.risingstep.com/script.js', websiteId: fixtureId }), []);
assert.deepEqual(loadTracker({ scriptSrc: 'https://user:secret@analytics.risingstep.com/script.js', websiteId: fixtureId }), []);
assert.deepEqual(loadTracker({ scriptSrc: 'javascript:alert(1)', websiteId: fixtureId }), []);

const loaded = loadTracker({ scriptSrc: defaultSrc, websiteId: `  ${fixtureId}  ` });
assert.equal(loaded.length, 1);
assert.equal(loaded[0].defer, true);
assert.equal(loaded[0].src, defaultSrc);
assert.equal(loaded[0]['data-website-id'], fixtureId);

for (const page of ['website/index.html', 'website/nl/index.html', 'website/paper/index.html']) {
  const html = fs.readFileSync(path.join(root, page), 'utf8');
  const configAt = html.indexOf('/assets/analytics-config.js');
  const loaderAt = html.indexOf('/assets/analytics.js');
  assert.ok(configAt > -1 && loaderAt > configAt, page);
}

function writeConfig(env) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'umami-'));
  const configPath = path.join(dir, 'analytics-config.js');
  const childEnv = { ...process.env, UMAMI_CONFIG_PATH: configPath };
  delete childEnv.UMAMI_WEBSITE_ID;
  delete childEnv.UMAMI_SCRIPT_SRC;
  Object.assign(childEnv, env);
  const result = spawnSync('sh', [path.join(root, 'docker/40-umami.sh')], {
    env: childEnv,
    encoding: 'utf8'
  });
  return { result, configPath, dir };
}

const missing = writeConfig({ UMAMI_WEBSITE_ID: '', UMAMI_SCRIPT_SRC: '' });
assert.equal(missing.result.status, 0, missing.result.stderr);
assert.match(missing.result.stderr, /UMAMI_WEBSITE_ID is unset/);
assert.deepEqual(loadTracker(readConfig(missing.configPath)), []);
assert.match(fs.readFileSync(missing.configPath, 'utf8'), /scriptSrc: "https:\/\/analytics\.risingstep\.com\/script\.js"/);

const enabled = writeConfig({ UMAMI_WEBSITE_ID: ` ${fixtureId}\n` });
assert.equal(enabled.result.status, 0, enabled.result.stderr);
const enabledScript = loadTracker(readConfig(enabled.configPath));
assert.equal(enabledScript.length, 1);
assert.equal(enabledScript[0].src, defaultSrc);
assert.equal(enabledScript[0]['data-website-id'], fixtureId);

const customSrc = 'https://analytics.risingstep.com/umami.js';
const custom = writeConfig({ UMAMI_WEBSITE_ID: fixtureId, UMAMI_SCRIPT_SRC: customSrc });
assert.equal(custom.result.status, 0, custom.result.stderr);
assert.equal(loadTracker(readConfig(custom.configPath))[0].src, customSrc);

for (const env of [
  { UMAMI_WEBSITE_ID: 'website-id' },
  { UMAMI_WEBSITE_ID: fixtureId, UMAMI_SCRIPT_SRC: 'http://analytics.risingstep.com/script.js' },
  { UMAMI_WEBSITE_ID: fixtureId, UMAMI_SCRIPT_SRC: 'https://analytics.risingstep.com/script.js?x=1' }
]) {
  const rejected = writeConfig(env);
  assert.notEqual(rejected.result.status, 0, JSON.stringify(Object.keys(env)));
  assert.equal(fs.existsSync(rejected.configPath), false);
}

function readConfig(configPath) {
  const sandbox = { window: {} };
  vm.runInNewContext(fs.readFileSync(configPath, 'utf8'), sandbox);
  return sandbox.window.NATURAL_SYSTEM_UMAMI;
}

console.log('Umami: empty id stays off, UUID and script URL are injected from the environment.');
