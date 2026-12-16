const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const root = path.join(__dirname, '..');
const read = relative => fs.readFileSync(path.join(root, relative), 'utf8');
const epochs = JSON.parse(read('website/assets/epochs.json'));
const source = read('website/assets/earth-time.js');
require('../website/assets/earth-time.js');
const earth = globalThis.NaturalEarthTime;

assert.equal(Date.parse(epochs.sunOrbit0.adoptedUtc), earth.equinox);
assert.equal(earth.universalMeridian, epochs.meridian.modelDegreesEast);
assert.equal(earth.position(earth.solarFrame(new Date(earth.equinox)), earth.universalMeridian), 0);

const declared = source.match(/const equinox = Date\.UTC\(([^)]+)\)/);
assert.ok(declared, 'earth-time.js keeps one inline epoch');
const parts = declared[1].split(',').map(part => Number(part.trim()));
assert.equal(Date.UTC(...parts), earth.equinox);
assert.equal(source.includes('14, 46, 0'), false);

const quoted = ['docs/ASTRONOMY.md', 'docs/SPEC.md', 'docs/DECISIONS.md', 'README.md', 'website/llms.txt'];
for (const file of quoted) {
  const text = read(file);
  assert.ok(text.includes(epochs.sunOrbit0.adoptedUtc), `${file} quotes Sun Orbit 0`);
  assert.ok(text.includes(epochs.moon0.adoptedUtc), `${file} quotes Moon 0`);
}

const astronomy = read('docs/ASTRONOMY.md');
assert.ok(astronomy.includes(epochs.sunOrbit0.previousUtc));
assert.ok(astronomy.includes(epochs.sunOrbit0.ephemerisUtc));
assert.ok(astronomy.includes(epochs.sunOrbit0.swissUtc));
assert.ok(astronomy.includes(epochs.moon0.ephemerisUtc));
assert.ok(astronomy.includes(epochs.moon0.swissUtc));
assert.ok(astronomy.includes(epochs.meridian.modelDegreesEast.toFixed(6)));
assert.ok(astronomy.includes(epochs.meridian.ephemerisDegreesEast.toFixed(6)));
assert.ok(astronomy.includes(epochs.meridian.previousModelDegreesEast.toFixed(6)));
assert.ok(astronomy.includes(epochs.ephemerides.primary.sha256));
assert.ok(astronomy.includes(epochs.ephemerides.secondary.sha256['sepl_18.se1']));
assert.ok(astronomy.includes(epochs.ephemerides.secondary.sha256['semo_18.se1']));

const place = epochs.moon0.place;
const latitude = place.zenithLatitude.toFixed(6);
const longitude = place.zenithLongitudeEast.toFixed(6);
assert.ok(astronomy.includes(latitude));
assert.ok(astronomy.includes(longitude));
assert.ok(astronomy.includes(place.eclipticLongitude.toFixed(6)));
assert.ok(read('docs/SPEC.md').includes(latitude));
assert.ok(read('docs/SPEC.md').includes(longitude));

for (const file of ['docs/Reinventing-Time-EN.md', 'website/paper/index.html']) {
  const text = read(file);
  assert.ok(text.includes('2026-03-20T14:45:57.449Z'), file);
  assert.ok(text.includes('2026-03-19T01:23:28.727Z'), file);
  assert.ok(text.includes(latitude), file);
  assert.ok(text.includes(longitude), file);
  assert.equal(text.includes('2026-03-20T14:46:00Z'), false, file);
}

for (const file of ['website/foundations/index.html', 'website/nl/foundations/index.html']) {
  const text = read(file);
  assert.ok(text.includes('/assets/epochs.json'), file);
  assert.equal(text.includes('2026-03-20T14:45'), false, file);
  assert.equal(text.includes('2026-03-19T01:23'), false, file);
  assert.equal(text.includes('140.367'), false, file);
  assert.equal(text.includes('160.397'), false, file);
  assert.equal(text.includes('0.993910'), false, file);
}

assert.ok(read('website/index.html').includes('href="/foundations/"'));
assert.ok(read('website/nl/index.html').includes('href="/nl/foundations/"'));
assert.ok(read('Dockerfile').includes('docs/ASTRONOMY.md'));

assert.ok(epochs.moon0.elongationOneSecondBefore < 0);
assert.ok(epochs.moon0.elongationOneSecondAfter > 0);
const separations = epochs.moon0.neighborSeparationSeconds.map(Math.abs);
assert.ok(separations[0] < separations[1]);
assert.ok(separations[0] < 3 * 86400);
assert.ok(separations[1] > 20 * 86400);
assert.ok(Date.parse(epochs.model.seriesRootUtc) < earth.equinox - 300000);
assert.ok(Date.parse('2010-01-01T00:00:00Z') >= Date.parse(epochs.model.supportedRange.start));
assert.ok(Date.parse('2050-12-31T23:00:00Z') <= Date.parse(epochs.model.supportedRange.end));
assert.equal(epochs.time.taiMinusUtcSeconds, 37);
assert.equal(epochs.conventions.topocentric, false);

console.log('Epochs: JSON, browser model, and quoted constants agree.');
