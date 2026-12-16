const assert = require('node:assert/strict');
require('../website/assets/earth-time.js');
const earth = globalThis.NaturalEarthTime;
const epoch = earth.equinox;
const day = 86400000;

const reading = (time, longitude = earth.universalMeridian) => earth.position(earth.solarFrame(new Date(time)), longitude);

function wrap1000(value) {
  const wrapped = value % 1000;
  const positive = wrapped < 0 ? wrapped + 1000 : wrapped;
  return positive === 0 || positive >= 1000 - 1e-9 ? 0 : positive;
}

function notation(value) {
  const ticks = Math.floor(value + 1e-12);
  let pulses = Math.floor((value - ticks) * 1000 + 1e-9);
  if (pulses >= 1000) return [ticks + 1, 0];
  return [ticks, pulses];
}

function turnIndex(time) {
  const fraction = reading(time) / 1000;
  const index = Math.round((time - epoch) / day - fraction);
  return index === 0 ? 0 : index;
}

function orbitFraction(time) {
  const longitude = earth.solarFrame(new Date(time)).apparentLongitude;
  const origin = earth.solarFrame(new Date(epoch)).apparentLongitude;
  return wrap1000((longitude - origin) / 360 * 1000);
}

function orbitIndex(time) {
  const fraction = orbitFraction(time) / 1000;
  const years = (time - epoch) / day / 365.242189;
  const index = Math.round(years - fraction);
  return index === 0 ? 0 : index;
}

assert.equal(reading(epoch), 0);
assert.deepEqual(notation(reading(epoch)), [0, 0]);
assert.equal(orbitFraction(epoch), 0);
assert.equal(turnIndex(epoch), 0);
assert.equal(orbitIndex(epoch), 0);

const rawLongitude = earth.solarFrame(new Date(epoch)).apparentLongitude;
const wrappedLongitude = wrap1000(rawLongitude / 360 * 1000) / 1000 * 360;
assert.ok(Math.min(wrappedLongitude, 360 - wrappedLongitude) > 0.001, 'Sun Orbit 0 is the epoch, not the series root');

assert.ok(reading(epoch - 1000) > 999.9);
assert.ok(reading(epoch + 1000) < 0.1);
assert.equal(turnIndex(epoch - 1000), -1);
assert.equal(turnIndex(epoch + 1000), 0);
assert.equal(orbitIndex(epoch - 1000), -1);
assert.equal(orbitIndex(epoch + 1000), 0);
assert.deepEqual(notation(reading(epoch - 40)), [999, 999]);
assert.deepEqual(notation(reading(epoch)), [0, 0]);

assert.ok(Math.abs(reading(epoch, earth.universalMeridian + 180) - 500) < 1e-6);

for (const time of [epoch, epoch - 10 * day, epoch + 40 * day, Date.parse('2015-07-04T00:00:00Z'), Date.parse('2044-11-12T18:30:00Z')]) {
  const universal = reading(time);
  for (const longitude of [-180, -74, 0, 4.3, 140, 180, earth.universalMeridian]) {
    const local = reading(time, longitude);
    const byLongitude = wrap1000(universal + (longitude - earth.universalMeridian) / 360 * 1000);
    assert.ok(Math.abs(wrap1000(local - byLongitude)) < 1e-6, `${longitude} at ${time}`);
    assert.ok(Math.abs(reading(time, longitude) - reading(time, longitude + 360)) < 1e-8);
  }
}

let previousTurn = null;
let previousOrbit = null;
for (const date of ['2010-01-01T00:00:00Z', '2016-03-20T12:00:00Z', '2026-03-20T14:45:57.449Z', '2033-09-22T00:00:00Z', '2050-12-31T23:00:00Z']) {
  const time = Date.parse(date);
  const value = reading(time);
  assert.ok(value >= 0 && value < 1000);
  const turn = turnIndex(time) + value / 1000;
  const orbit = orbitIndex(time) + orbitFraction(time) / 1000;
  if (previousTurn !== null) {
    assert.ok(turn > previousTurn);
    assert.ok(orbit > previousOrbit);
  }
  previousTurn = turn;
  previousOrbit = orbit;
}

assert.ok(turnIndex(Date.parse('2010-01-01T00:00:00Z')) < 0);
assert.ok(orbitIndex(Date.parse('2010-01-01T00:00:00Z')) < 0);
assert.ok(turnIndex(Date.parse('2050-12-31T23:00:00Z')) > 0);

console.log('Earth time: epoch, boundaries, unwrap, and longitude checks passed.');
