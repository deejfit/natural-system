(() => {
  const status = document.querySelector('[data-epoch-status]');
  const dutch = document.documentElement.lang === 'nl';
  const pad = (value, width = 2) => String(value).padStart(width, '0');

  function utc(iso) {
    const match = iso.match(/^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2}):(\d{2})\.(\d+)Z$/);
    const fraction = match[5].padEnd(6, '0').slice(0, 6);
    let milliseconds = Math.round(Number(fraction) / 1000);
    let second = Number(match[4]);
    let minute = Number(match[3]);
    let hour = Number(match[2]);
    if (milliseconds === 1000) {
      milliseconds = 0;
      second += 1;
    }
    if (second === 60) {
      second = 0;
      minute += 1;
    }
    if (minute === 60) {
      minute = 0;
      hour += 1;
    }
    return `${match[1]} ${pad(hour)}:${pad(minute)}:${pad(second)}.${pad(milliseconds, 3)} UTC`;
  }

  function number(value, digits, suffix) {
    const text = Object.is(Number(value), -0) ? (0).toFixed(digits) : Number(value).toFixed(digits);
    return `${dutch ? text.replace('.', ',') : text}${suffix}`;
  }

  function hemisphere(value, north, south) {
    return number(Math.abs(value), 6, `° ${value >= 0 ? north : south}`);
  }

  function circle(value) {
    let wrapped = value % 360;
    if (wrapped < 0) wrapped += 360;
    if (wrapped > 180) wrapped -= 360;
    if (Math.abs(wrapped) < 5e-7) wrapped = 0;
    return number(wrapped, 6, '°');
  }

  fetch('/assets/epochs.json')
    .then(response => {
      if (!response.ok) throw new Error(String(response.status));
      return response.json();
    })
    .then(epochs => {
      const sun = epochs.sunOrbit0;
      const moon = epochs.moon0;
      const meridian = epochs.meridian;
      const time = epochs.time;
      const places = epochs.model.placesAtAdoptedEquinox;
      const agreement = epochs.ephemerides.agreement;
      const leadDays = (Date.parse(sun.adoptedUtc) - Date.parse(moon.adoptedUtc)) / 86400000;
      const values = {
        sun: utc(sun.adoptedUtc),
        moon: utc(moon.adoptedUtc),
        'previous-sun': utc(sun.previousUtc),
        'sun-ephemeris': utc(sun.ephemerisUtc),
        'sun-swiss': utc(sun.swissUtc),
        'moon-ephemeris': utc(moon.ephemerisUtc),
        'moon-swiss': utc(moon.swissUtc),
        'series-root': utc(epochs.model.seriesRootUtc),
        meridian: number(meridian.modelDegreesEast, 6, '° E'),
        'previous-meridian': number(meridian.previousModelDegreesEast, 6, '° E'),
        'ephemeris-meridian': number(meridian.ephemerisDegreesEast, 6, '° E'),
        'meridian-difference': number(meridian.differenceArcseconds, 2, '″'),
        'method-meridian': number(Math.abs(meridian.methodDifferenceArcseconds), 5, '″'),
        'jd-utc': sun.julianDate.UTC.toFixed(9),
        'jd-ut1': sun.julianDate.UT1.toFixed(9),
        'jd-tt': sun.julianDate.TT.toFixed(9),
        'jd-tdb': sun.julianDate.TDB.toFixed(9),
        'moon-jd-utc': moon.julianDate.UTC.toFixed(9),
        'moon-jd-ut1': moon.julianDate.UT1.toFixed(9),
        'moon-jd-tt': moon.julianDate.TT.toFixed(9),
        'moon-jd-tdb': moon.julianDate.TDB.toFixed(9),
        tai: number(time.taiMinusUtcSeconds, 0, ' s'),
        dut1: number(time.dut1Seconds, 6, ' s'),
        'iers-delta': number(time.iersDeltaTSeconds, 3, ' s'),
        'runtime-delta': number(time.runtimeDeltaTSeconds, 3, ' s'),
        'delta-gap': number(time.runtimeDeltaTSeconds - time.iersDeltaTSeconds, 3, ' s'),
        truncation: number(epochs.model.truncationSeconds, 1, ' s'),
        apparent: circle(places.de440ApparentSunDegrees),
        geometric: circle(places.de440GeometricSunDegrees),
        'method-equinox': number(Math.abs(agreement.equinoxSeconds) * 1000, 2, ' ms'),
        'method-moon': number(Math.abs(agreement.moonSeconds) * 1000, 2, ' ms'),
        'equinox-rounding': number(Math.abs(sun.differenceSeconds) * 1000, 3, ' ms'),
        'moon-rounding': number(Math.abs(moon.differenceSeconds) * 1000, 3, ' ms'),
        shift: number(Math.abs(sun.shiftFromPreviousSeconds), 3, ' s'),
        lead: number(leadDays, 2, dutch ? ' dagen eerder' : ' days earlier'),
        'moon-place': `${hemisphere(moon.place.zenithLatitude, 'N', 'S')}, ${hemisphere(moon.place.zenithLongitudeEast, 'E', 'W')}`,
        'moon-longitude': number(moon.place.eclipticLongitude, 6, '°')
      };
      for (const node of document.querySelectorAll('[data-epoch]')) {
        const value = values[node.dataset.epoch];
        if (value === undefined) continue;
        node.textContent = value;
        if (node.tagName === 'TIME') {
          const iso = {
            sun: sun.adoptedUtc,
            moon: moon.adoptedUtc,
            'previous-sun': sun.previousUtc,
            'sun-ephemeris': sun.ephemerisUtc,
            'sun-swiss': sun.swissUtc,
            'moon-ephemeris': moon.ephemerisUtc,
            'moon-swiss': moon.swissUtc,
            'series-root': epochs.model.seriesRootUtc
          }[node.dataset.epoch];
          if (iso) node.dateTime = iso;
        }
      }
    })
    .catch(() => {
      if (status) status.hidden = false;
    });
})();
