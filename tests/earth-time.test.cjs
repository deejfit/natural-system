const assert = require('node:assert/strict');
require('../website/assets/earth-time.js');
const earth = globalThis.NaturalEarthTime;
const epoch = Date.parse('2026-03-20T14:46:00Z');
const reading = (time, longitude = earth.universalMeridian) => earth.position(earth.solarFrame(new Date(time)), longitude);
assert.equal(earth.equinox, epoch);
assert.equal(reading(epoch), 0);
assert.ok(Math.abs(earth.universalMeridian - 140.35658130141732) < 1e-8);
assert.ok(reading(epoch - 1000) > 999.9, 'Wrap from end of Turn');
assert.ok(reading(epoch + 1000) < 0.1, 'Advance into new Turn');
assert.ok(Math.abs(reading(epoch, earth.universalMeridian + 180) - 500) < 1e-8, 'Opposite meridian is noon');
for (const date of ['2026-01-01T00:00:00Z', '2026-12-12T09:00:00Z', '2027-03-20T20:23:31Z']) {
  for (const longitude of [-180, -74, 0, 4.3, 140, 180]) {
    const value = reading(Date.parse(date), longitude);
    assert.ok(value >= 0 && value < 1000);
    assert.ok(Math.abs(value - reading(Date.parse(date), longitude + 360)) < 1e-8);
  }
}
console.log('Earth time: March 2026 origin, midnight wrap, noon and longitude checks passed.');
