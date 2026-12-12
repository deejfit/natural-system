(() => {
  'use strict';

  const millisecondsPerDay = 86400000;
  const radians = degrees => degrees * Math.PI / 180;
  const degrees = angle => angle * 180 / Math.PI;

  function wrap360(angle) {
    const wrapped = angle % 360;
    return wrapped < 0 ? wrapped + 360 : wrapped;
  }

  function signedAngle(angle) {
    const wrapped = wrap360(angle);
    return wrapped > 180 ? wrapped - 360 : wrapped;
  }

  function julianDay(utc) {
    const midnight = new Date(utc.getTime());
    midnight.setUTCHours(0, 0, 0, 0);
    const midnightJulianDay = midnight.getTime() / millisecondsPerDay + 2440587.5;
    const fraction = (utc.getTime() - midnight.getTime()) / millisecondsPerDay;
    return midnightJulianDay + fraction;
  }

  function solarFrame(utc) {
    const daysSinceJ2000 = julianDay(utc) - 2451545;
    const ut = daysSinceJ2000 / 36525;
    const year = utc.getUTCFullYear() + (utc.getUTCMonth() + 0.5) / 12;
    const from2000 = year - 2000;
    const deltaT = 62.92 + 0.32217 * from2000 + 0.005589 * from2000 * from2000;
    const tt = (daysSinceJ2000 + deltaT / 86400) / 36525;
    const anomaly = radians(357.52911 + tt * (35999.05029 - tt * 0.0001537));
    const centre = Math.sin(anomaly) * (1.914602 - tt * (0.004817 + 0.000014 * tt))
      + Math.sin(2 * anomaly) * (0.019993 - 0.000101 * tt)
      + Math.sin(3 * anomaly) * 0.000289;
    const omega = radians(125.04 - 1934.136 * tt);
    const apparentLongitude = 280.46646 + tt * (36000.76983 + tt * 0.0003032)
      + centre - 0.00569 - 0.00478 * Math.sin(omega);
    const obliquitySeconds = 21.448 - tt * (46.815 + tt * (0.00059 - tt * 0.001813));
    const obliquity = radians(23 + (26 + obliquitySeconds / 60) / 60 + 0.00256 * Math.cos(omega));
    const longitude = radians(apparentLongitude);
    const rightAscension = wrap360(degrees(Math.atan2(
      Math.cos(obliquity) * Math.sin(longitude), Math.cos(longitude)
    )));
    const meanSidereal = wrap360(280.46061837 + 360.98564736629 * daysSinceJ2000
      + 0.000387933 * ut * ut - ut * ut * ut / 38710000);
    const equationOfEquinoxes = -(17.20 / 3600) * Math.sin(omega) * Math.cos(obliquity);

    return {
      apparentLongitude,
      rightAscension,
      sidereal: wrap360(meanSidereal + equationOfEquinoxes)
    };
  }

  // Match ReTime's millisecond search for the Sun's longitude crossing zero.
  function findMarchEquinox2027() {
    let low = Date.UTC(2027, 2, 20, 18);
    let high = Date.UTC(2027, 2, 20, 23);
    while (high - low > 1) {
      const middle = low + Math.floor((high - low) / 2);
      const sun = solarFrame(new Date(middle));
      if (signedAngle(sun.apparentLongitude) < 0) low = middle;
      else high = middle;
    }
    return high;
  }

  const equinox = findMarchEquinox2027();
  const reference = solarFrame(new Date(equinox));
  const universalMeridian = signedAngle(180 - reference.sidereal + reference.rightAscension);

  function position(frame, longitude) {
    const hourAngle = signedAngle(frame.sidereal + longitude - frame.rightAscension);
    const ticks = wrap360(hourAngle + 180) / 360 * 1000;
    return ticks >= 1000 - 1e-9 ? 0 : ticks;
  }

  globalThis.NaturalEarthTime = Object.freeze({ equinox, universalMeridian, solarFrame, position });
})();
