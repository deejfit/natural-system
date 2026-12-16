#!/usr/bin/env python3
"""Verify the Natural System epochs with two JPL-based ephemerides.

The root finders do not read the published timestamps. After both methods
agree, the March equinox is kept only when the Development Ephemeris result
falls within half a second of the previously published instant. Otherwise the
Development Ephemeris instant replaces it.

Skyfield reads the JPL DE440 short kernel. Swiss Ephemeris reads its
compressed DE441 files. Both descend from JPL development ephemerides.

Run from the repository root:

    python3 -m venv .venv
    .venv/bin/pip install -r requirements-verify.txt
    .venv/bin/python scripts/verify_epochs.py

The first run downloads de440s.bsp, the Swiss Ephemeris files for 1800–2399,
and the IERS finals series into the cache directory. Node tests do not run
this script and do not download those files.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get('NS_EPHEMERIS_CACHE', Path.home() / '.cache' / 'natural-system-ephemeris'))
EPOCHS_PATH = ROOT / 'website' / 'assets' / 'epochs.json'

# Compared only after the roots are solved. Not a seed and not a bracket.
PREVIOUS_EQUINOX_UTC = '2026-03-20T14:46:00.000000Z'

INSTANT_LIMIT_SECONDS = 2.0
MERIDIAN_LIMIT_ARCSECONDS = 1.0
PRESERVE_LIMIT_SECONDS = 0.5
DAY_SECONDS = 86400.0
TAI_MINUS_TT = 32.184
SWISS_PLANETS = 'https://raw.githubusercontent.com/aloistr/swisseph/master/ephe/sepl_18.se1'
SWISS_MOON = 'https://raw.githubusercontent.com/aloistr/swisseph/master/ephe/semo_18.se1'

# Earth rotation of the midnight meridian, arcseconds of longitude per second.
MERIDIAN_RATE_ARCSECONDS_PER_SECOND = 15.041


def signed_angle(degrees):
    wrapped = degrees % 360.0
    if wrapped > 180.0:
        wrapped -= 360.0
    return wrapped


def wrap360(degrees):
    wrapped = degrees % 360.0
    return wrapped + 360.0 if wrapped < 0.0 else wrapped


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def download(url, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists() and destination.stat().st_size > 0:
        return
    temporary = destination.with_suffix(destination.suffix + '.part')
    request = urllib.request.Request(url, headers={'User-Agent': 'natural-system-verify-epochs'})
    with urllib.request.urlopen(request, timeout=120) as response, temporary.open('wb') as handle:
        while True:
            block = response.read(1 << 20)
            if not block:
                break
            handle.write(block)
    temporary.replace(destination)


def bisect(function, start, end, iterations=70):
    left, right = start, end
    left_value = function(left)
    right_value = function(right)
    if left_value == 0.0:
        return left
    if right_value == 0.0:
        return right
    if left_value * right_value > 0.0:
        raise RuntimeError(f'no sign change between {start} and {end}: {left_value} .. {right_value}')
    for _ in range(iterations):
        mid = (left + right) / 2.0
        mid_value = function(mid)
        if left_value * mid_value <= 0.0:
            right, right_value = mid, mid_value
        else:
            left, left_value = mid, mid_value
    return (left + right) / 2.0


def find_crossings(function, start_jd, end_jd, step_days, maximum_abs=40.0):
    """Find zeros of a signed angle. Ignore the branch cut near ±180°."""
    roots = []
    previous = start_jd
    previous_value = function(previous)
    instant = start_jd + step_days
    while instant <= end_jd + step_days / 2.0:
        value = function(instant)
        near_zero = abs(previous_value) < maximum_abs and abs(value) < maximum_abs
        if near_zero and (previous_value == 0.0 or previous_value * value < 0.0):
            roots.append(bisect(function, previous, instant))
        previous, previous_value = instant, value
        instant += step_days
    return roots


def utc_from_tt(timescale, jd_tt):
    return timescale.tt_jd(jd_tt)


def iso_utc(time):
    return time.utc_iso(places=6)


def julian_dates(time):
    leap_seconds = float(time.dut1) + float(time.delta_t) - TAI_MINUS_TT
    tt = float(time.tt)
    utc = tt - (leap_seconds + TAI_MINUS_TT) / DAY_SECONDS
    ut1 = utc + float(time.dut1) / DAY_SECONDS
    return {
        'UTC': utc,
        'UT1': ut1,
        'TT': tt,
        'TDB': float(time.tdb),
        'taiMinusUtcSeconds': leap_seconds,
        'dut1Seconds': float(time.dut1),
        'deltaTSeconds': float(time.delta_t),
    }


def runtime_delta_t(time):
    """The polynomial embedded in website/assets/earth-time.js. Not used to solve."""
    year, month, day, hour, minute, second = time.utc
    fractional_year = year + (month - 1 + 0.5) / 12.0
    from_2000 = fractional_year - 2000.0
    return 62.92 + 0.32217 * from_2000 + 0.005589 * from_2000 * from_2000


def model_meridian(utc_iso):
    """East longitude where the browser series reads Earth Universal 000.

    This copies the Meeus-style series in earth-time.js. It is the runtime
    fit at the adopted instant, not an ephemeris meridian.
    """
    moment = datetime.strptime(utc_iso, '%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=timezone.utc)
    midnight = moment.replace(hour=0, minute=0, second=0, microsecond=0)
    midnight_jd = midnight.timestamp() / DAY_SECONDS + 2440587.5
    fraction = (moment - midnight).total_seconds() / DAY_SECONDS
    julian = midnight_jd + fraction
    days = julian - 2451545.0
    ut = days / 36525.0
    year = moment.year + (moment.month - 1 + 0.5) / 12.0
    from_2000 = year - 2000.0
    delta_t = 62.92 + 0.32217 * from_2000 + 0.005589 * from_2000 * from_2000
    tt = (days + delta_t / DAY_SECONDS) / 36525.0
    anomaly = math.radians(357.52911 + tt * (35999.05029 - tt * 0.0001537))
    centre = (math.sin(anomaly) * (1.914602 - tt * (0.004817 + 0.000014 * tt))
              + math.sin(2 * anomaly) * (0.019993 - 0.000101 * tt)
              + math.sin(3 * anomaly) * 0.000289)
    omega = math.radians(125.04 - 1934.136 * tt)
    longitude = (280.46646 + tt * (36000.76983 + tt * 0.0003032)
                 + centre - 0.00569 - 0.00478 * math.sin(omega))
    obliquity_seconds = 21.448 - tt * (46.815 + tt * (0.00059 - tt * 0.001813))
    obliquity = math.radians(23 + (26 + obliquity_seconds / 60.0) / 60.0 + 0.00256 * math.cos(omega))
    longitude_radians = math.radians(longitude)
    right_ascension = wrap360(math.degrees(math.atan2(
        math.cos(obliquity) * math.sin(longitude_radians), math.cos(longitude_radians))))
    mean_sidereal = wrap360(280.46061837 + 360.98564736629 * days
                            + 0.000387933 * ut * ut - ut * ut * ut / 38710000.0)
    equation = -(17.20 / 3600.0) * math.sin(omega) * math.cos(obliquity)
    sidereal = wrap360(mean_sidereal + equation)
    return signed_angle(180.0 - sidereal + right_ascension), longitude


class SkyfieldEphemeris:
    def __init__(self, cache):
        from skyfield.api import Loader
        from skyfield.framelib import ecliptic_frame
        self.loader = Loader(str(cache), verbose=True)
        self.kernel = self.loader('de440s.bsp')
        self.timescale = self.loader.timescale(builtin=False)
        self.ecliptic = ecliptic_frame
        self.earth = self.kernel['earth']
        self.sun = self.kernel['sun']
        self.moon = self.kernel['moon']
        self.path = cache / 'de440s.bsp'

    def time(self, jd_tt):
        return self.timescale.tt_jd(jd_tt)

    def longitudes(self, jd_tt):
        moment = self.time(jd_tt)
        sun = self.earth.at(moment).observe(self.sun)
        moon = self.earth.at(moment).observe(self.moon)
        apparent_sun = sun.apparent()
        apparent_moon = moon.apparent()
        _, sun_longitude, _ = apparent_sun.frame_latlon(self.ecliptic)
        _, moon_longitude, _ = apparent_moon.frame_latlon(self.ecliptic)
        _, geometric_sun, _ = sun.frame_latlon(self.ecliptic)
        true_sun = self.kernel['sun'].at(moment) - self.earth.at(moment)
        _, true_longitude, _ = true_sun.frame_latlon(self.ecliptic)
        right_ascension, _, _ = apparent_sun.radec(epoch='date')
        return {
            'sun': signed_angle(sun_longitude.degrees),
            'moon': signed_angle(moon_longitude.degrees),
            'elongation': signed_angle(moon_longitude.degrees - sun_longitude.degrees),
            'astrometricSun': wrap360(geometric_sun.degrees),
            'geometricSun': wrap360(true_longitude.degrees),
            'apparentSun': wrap360(sun_longitude.degrees),
            'rightAscensionHours': right_ascension.hours,
            'gastHours': float(moment.gast),
        }

    def meridian(self, jd_tt):
        place = self.longitudes(jd_tt)
        return meridian_east(place['gastHours'], place['rightAscensionHours'])


class SwissEphemeris:
    def __init__(self, cache):
        import swisseph as swe
        download(SWISS_PLANETS, cache / 'sepl_18.se1')
        download(SWISS_MOON, cache / 'semo_18.se1')
        swe.set_ephe_path(str(cache))
        self.swe = swe
        self.flags = swe.FLG_SWIEPH | swe.FLG_SPEED
        probe, flag = self._calc(2451545.0, swe.SUN, self.flags)
        if not flag & swe.FLG_SWIEPH:
            raise RuntimeError('Swiss Ephemeris did not use the compressed JPL files')
        self.version = swe.version

    def _calc(self, jd_tt, body, flags):
        result = self.swe.calc(jd_tt, body, flags)
        coordinates, flag = result
        if not isinstance(coordinates, (tuple, list)):
            raise RuntimeError(f'unexpected Swiss Ephemeris result: {result!r}')
        return coordinates, flag

    def longitudes(self, jd_tt, ut1_jd):
        swe = self.swe
        sun, sun_flag = self._calc(jd_tt, swe.SUN, self.flags)
        moon, moon_flag = self._calc(jd_tt, swe.MOON, self.flags)
        if not (sun_flag & swe.FLG_SWIEPH and moon_flag & swe.FLG_SWIEPH):
            raise RuntimeError('Swiss Ephemeris left the JPL-based files')
        equatorial, _ = self._calc(jd_tt, swe.SUN, self.flags | swe.FLG_EQUATORIAL)
        geometric, _ = self._calc(jd_tt, swe.SUN, self.flags | swe.FLG_TRUEPOS)
        return {
            'sun': signed_angle(sun[0]),
            'moon': signed_angle(moon[0]),
            'elongation': signed_angle(moon[0] - sun[0]),
            'apparentSun': wrap360(sun[0]),
            'geometricSun': wrap360(geometric[0]),
            'rightAscensionHours': equatorial[0] / 15.0,
            'gastHours': float(swe.sidtime(ut1_jd)) % 24.0,
        }

    def meridian(self, jd_tt, ut1_jd):
        place = self.longitudes(jd_tt, ut1_jd)
        return meridian_east(place['gastHours'], place['rightAscensionHours'])


def series_longitude_root():
    """UTC when the browser series itself crosses longitude 0.

    That crossing is earlier than the verified equinox. It is recorded so
    the truncation cannot be mistaken for Sun Orbit 0.
    """
    start = datetime(2026, 3, 20, 12, 0, tzinfo=timezone.utc)

    def value(seconds):
        moment = start + timedelta(seconds=seconds)
        text = moment.strftime('%Y-%m-%dT%H:%M:%S.%fZ')
        return signed_angle(model_meridian(text)[1])

    seconds = bisect(value, 0.0, 6 * 3600.0)
    return start + timedelta(seconds=seconds)


def moon_place_skyfield(ephemeris, jd_tt):
    """Where the apparent Moon stands at the adopted new moon.

    The zenith coordinates are the geocentric point on Earth where that
    Moon is overhead. The ecliptic longitude is the longitude it shares
    with the Sun.
    """
    moment = ephemeris.time(jd_tt)
    apparent_moon = ephemeris.earth.at(moment).observe(ephemeris.moon).apparent()
    apparent_sun = ephemeris.earth.at(moment).observe(ephemeris.sun).apparent()
    moon_latitude, moon_longitude, _ = apparent_moon.frame_latlon(ephemeris.ecliptic)
    _, sun_longitude, _ = apparent_sun.frame_latlon(ephemeris.ecliptic)
    right_ascension, declination, _ = apparent_moon.radec(epoch='date')
    return {
        'eclipticLongitude': wrap360(moon_longitude.degrees),
        'moonEclipticLatitude': moon_latitude.degrees,
        'sunEclipticLongitude': wrap360(sun_longitude.degrees),
        'zenithLatitude': declination.degrees,
        'zenithLongitudeEast': signed_angle((right_ascension.hours - float(moment.gast)) * 15.0),
    }


def moon_place_swiss(ephemeris, jd_tt, ut1_jd):
    swe = ephemeris.swe
    equatorial = ephemeris.flags | swe.FLG_EQUATORIAL
    moon_ecliptic, moon_flag = ephemeris._calc(jd_tt, swe.MOON, ephemeris.flags)
    sun_ecliptic, sun_flag = ephemeris._calc(jd_tt, swe.SUN, ephemeris.flags)
    moon_equator, equator_flag = ephemeris._calc(jd_tt, swe.MOON, equatorial)
    if not (moon_flag & swe.FLG_SWIEPH and sun_flag & swe.FLG_SWIEPH and equator_flag & swe.FLG_SWIEPH):
        raise RuntimeError('Swiss Ephemeris left the JPL-based files')
    sidereal_hours = float(swe.sidtime(ut1_jd)) % 24.0
    return {
        'eclipticLongitude': wrap360(moon_ecliptic[0]),
        'moonEclipticLatitude': moon_ecliptic[1],
        'sunEclipticLongitude': wrap360(sun_ecliptic[0]),
        'zenithLatitude': moon_equator[1],
        'zenithLongitudeEast': signed_angle(moon_equator[0] - sidereal_hours * 15.0),
    }


def meridian_east(gast_hours, right_ascension_hours):
    longitude_hours = (12.0 - gast_hours + right_ascension_hours) % 24.0
    return signed_angle(longitude_hours * 15.0)


def require_northward(function, root):
    earlier = function(root - 0.01)
    later = function(root + 0.01)
    if not earlier < 0.0 < later:
        raise RuntimeError(f'crossing at {root} is not northward: {earlier} -> {later}')


def seconds_between(later, earlier):
    return (float(later.tt) - float(earlier.tt)) * DAY_SECONDS


def timescale_from_iso(timescale, text):
    moment = datetime.strptime(text, '%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=timezone.utc)
    return timescale.utc(
        moment.year, moment.month, moment.day,
        moment.hour, moment.minute,
        moment.second + moment.microsecond / 1e6,
    )


def millisecond_iso(time):
    text = time.utc_iso(places=3)
    if not text.endswith('Z'):
        raise RuntimeError(f'unexpected UTC format: {text}')
    return text[:-1] + '000Z'


def place_summary(ephemeris, jd_tt, ut1_jd=None):
    if ut1_jd is None:
        return ephemeris.longitudes(jd_tt)
    return ephemeris.longitudes(jd_tt, ut1_jd)


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    print(f'Cache: {CACHE}', flush=True)
    sky = SkyfieldEphemeris(CACHE)
    swiss = SwissEphemeris(CACHE)
    import skyfield
    timescale = sky.timescale

    def sky_sun(jd_tt):
        return sky.longitudes(jd_tt)['sun']

    def swiss_sun(jd_tt):
        ut1 = float(sky.time(jd_tt).ut1)
        return swiss.longitudes(jd_tt, ut1)['sun']

    def sky_elongation(jd_tt):
        return sky.longitudes(jd_tt)['elongation']

    def swiss_elongation(jd_tt):
        ut1 = float(sky.time(jd_tt).ut1)
        return swiss.longitudes(jd_tt, ut1)['elongation']

    march = timescale.utc(2026, 3, 1)
    april = timescale.utc(2026, 4, 1)
    january = timescale.utc(2026, 1, 1)
    june = timescale.utc(2026, 6, 1)

    sky_equinox_tt = bisect(sky_sun, float(march.tt), float(april.tt))
    swiss_equinox_tt = bisect(swiss_sun, float(march.tt), float(april.tt))
    require_northward(sky_sun, sky_equinox_tt)
    require_northward(swiss_sun, swiss_equinox_tt)

    sky_moons = find_crossings(sky_elongation, float(january.tt), float(june.tt), 1.0)
    swiss_moons = find_crossings(swiss_elongation, float(january.tt), float(june.tt), 1.0)
    for root in sky_moons:
        require_northward(sky_elongation, root)
    for root in swiss_moons:
        require_northward(swiss_elongation, root)

    def nearest(roots, target):
        return min(roots, key=lambda root: abs(root - target))

    sky_moon_tt = nearest(sky_moons, sky_equinox_tt)
    swiss_moon_tt = nearest(swiss_moons, swiss_equinox_tt)

    sky_equinox = sky.time(sky_equinox_tt)
    swiss_equinox = sky.time(swiss_equinox_tt)
    sky_moon = sky.time(sky_moon_tt)
    swiss_moon = sky.time(swiss_moon_tt)

    equinox_seconds = seconds_between(swiss_equinox, sky_equinox)
    moon_seconds = seconds_between(swiss_moon, sky_moon)
    sky_meridian = sky.meridian(sky_equinox_tt)
    swiss_meridian = swiss.meridian(sky_equinox_tt, float(sky_equinox.ut1))
    meridian_arcseconds = (swiss_meridian - sky_meridian) * 3600.0

    sky_own_meridian = sky_meridian
    swiss_own_meridian = swiss.meridian(swiss_equinox_tt, float(swiss_equinox.ut1))
    rotation = -MERIDIAN_RATE_ARCSECONDS_PER_SECOND * equinox_seconds
    meridian_beyond_rotation = (swiss_own_meridian - sky_own_meridian) * 3600.0 - rotation

    previous = timescale_from_iso(timescale, PREVIOUS_EQUINOX_UTC)
    equinox_shift = seconds_between(sky_equinox, previous)
    preserve = abs(equinox_shift) <= PRESERVE_LIMIT_SECONDS
    adopted_equinox_iso = PREVIOUS_EQUINOX_UTC if preserve else millisecond_iso(sky_equinox)
    adopted_moon_iso = millisecond_iso(sky_moon)
    adopted_equinox = timescale_from_iso(timescale, adopted_equinox_iso)
    adopted_moon = timescale_from_iso(timescale, adopted_moon_iso)

    model_longitude_east, model_solar_longitude = model_meridian(adopted_equinox_iso)
    previous_model_longitude, _ = model_meridian(PREVIOUS_EQUINOX_UTC)
    series_root = series_longitude_root()
    series_root_iso = series_root.strftime('%Y-%m-%dT%H:%M:%S.%fZ')
    truncation_seconds = (datetime.strptime(adopted_equinox_iso, '%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=timezone.utc) - series_root).total_seconds()
    scales = julian_dates(adopted_equinox)
    moon_scales = julian_dates(adopted_moon)
    places = sky.longitudes(float(adopted_equinox.tt))
    swiss_at_adopted = swiss.longitudes(float(adopted_equinox.tt), float(adopted_equinox.ut1))

    def moon_record(roots, target):
        records = []
        for root in roots:
            moment = sky.time(root)
            records.append({
                'utc': moment.utc_iso(places=3),
                'separationFromEquinoxSeconds': seconds_between(moment, sky_equinox),
            })
        records.sort(key=lambda item: abs(item['separationFromEquinoxSeconds']))
        return records

    sky_neighbors = moon_record(sky_moons, sky_equinox_tt)
    nearest_three = [item for item in sky_neighbors if abs(item['separationFromEquinoxSeconds']) > 1.0][:2]
    closest = sky_neighbors[0]
    if abs(closest['separationFromEquinoxSeconds']) > min(abs(item['separationFromEquinoxSeconds']) for item in nearest_three):
        raise RuntimeError('the new moon nearest the equinox was not identified')
    march_is_nearest = abs(seconds_between(sky_moon, sky_equinox)) < min(
        abs(item['separationFromEquinoxSeconds']) for item in sky_neighbors[1:]
    )
    if not march_is_nearest:
        raise RuntimeError('a more distant new moon was closer to the equinox')

    before = sky.longitudes(float(adopted_moon.tt) - 1.0 / DAY_SECONDS)
    after = sky.longitudes(float(adopted_moon.tt) + 1.0 / DAY_SECONDS)
    de_place = moon_place_skyfield(sky, float(adopted_moon.tt))
    swiss_place = moon_place_swiss(swiss, float(adopted_moon.tt), float(adopted_moon.ut1))
    place_arcseconds = max(
        abs(de_place['zenithLongitudeEast'] - swiss_place['zenithLongitudeEast']),
        abs(de_place['zenithLatitude'] - swiss_place['zenithLatitude']),
        abs(signed_angle(de_place['eclipticLongitude'] - swiss_place['eclipticLongitude'])),
    ) * 3600.0

    disagreement = (
        abs(equinox_seconds) > INSTANT_LIMIT_SECONDS
        or abs(moon_seconds) > INSTANT_LIMIT_SECONDS
        or abs(meridian_arcseconds) > MERIDIAN_LIMIT_ARCSECONDS
        or abs(meridian_beyond_rotation) > MERIDIAN_LIMIT_ARCSECONDS
        or place_arcseconds > MERIDIAN_LIMIT_ARCSECONDS
    )

    import swisseph
    report = {
        'passed': not disagreement,
        'equinox': {
            'de440Utc': iso_utc(sky_equinox),
            'swissUtc': iso_utc(swiss_equinox),
            'differenceSeconds': equinox_seconds,
            'previouslyPublishedUtc': PREVIOUS_EQUINOX_UTC,
            'shiftFromPreviousSeconds': equinox_shift,
            'preserved': preserve,
        },
        'meridian': {
            'de440DegreesEast': sky_meridian,
            'swissDegreesEastAtDe440Instant': swiss_meridian,
            'differenceArcseconds': meridian_arcseconds,
            'swissDegreesEastAtSwissInstant': swiss_own_meridian,
            'differenceBeyondRotationArcseconds': meridian_beyond_rotation,
        },
        'moon': {
            'de440Utc': iso_utc(sky_moon),
            'swissUtc': iso_utc(swiss_moon),
            'differenceSeconds': moon_seconds,
            'de440Neighbors': sky_neighbors,
            'swissCount': len(swiss_moons),
        },
        'placesAtAdoptedEquinox': {
            'de440ApparentSun': places['apparentSun'],
            'de440AstrometricSun': places['astrometricSun'],
            'de440GeometricSun': places['geometricSun'],
            'swissApparentSun': swiss_at_adopted['apparentSun'],
            'swissGeometricSun': swiss_at_adopted['geometricSun'],
            'modelApparentLongitude': wrap360(model_solar_longitude),
        },
        'libraries': {
            'skyfield': skyfield.__version__,
            'swisseph': swisseph.version,
        },
    }
    print(json.dumps(report, indent=2))

    if disagreement:
        print(
            'STOP: the ephemerides disagree by more than '
            f'{INSTANT_LIMIT_SECONDS} s or {MERIDIAN_LIMIT_ARCSECONDS} arcsec. '
            'epochs.json was not written and the published constants stay.',
            file=sys.stderr,
        )
        return 2

    document = {
        'sunOrbit0': {
            'role': 'Sun Orbit 0 and Earth Turn 0',
            'definition': 'Apparent geocentric ecliptic longitude of the Sun on the equinox of date, crossing 0 degrees northward.',
            'adoptedUtc': adopted_equinox_iso,
            'ephemerisUtc': iso_utc(sky_equinox),
            'swissUtc': iso_utc(swiss_equinox),
            'previousUtc': PREVIOUS_EQUINOX_UTC,
            'shiftFromPreviousSeconds': equinox_shift,
            'differenceSeconds': seconds_between(sky_equinox, adopted_equinox),
            'adoption': 'preserved' if preserve else 'precision-correction',
            'julianDate': {key: scales[key] for key in ('UTC', 'UT1', 'TT', 'TDB')},
        },
        'moon0': {
            'role': 'Moon 0',
            'definition': 'Apparent geocentric ecliptic longitude of the Moon minus the Sun equals 0, and this new moon is closer to Sun Orbit 0 than the neighboring new moons.',
            'adoptedUtc': adopted_moon_iso,
            'ephemerisUtc': iso_utc(sky_moon),
            'swissUtc': iso_utc(swiss_moon),
            'differenceSeconds': seconds_between(sky_moon, adopted_moon),
            'adoption': 'established',
            'julianDate': {key: moon_scales[key] for key in ('UTC', 'UT1', 'TT', 'TDB')},
            'place': {
                'zenithLatitude': de_place['zenithLatitude'],
                'zenithLongitudeEast': de_place['zenithLongitudeEast'],
                'eclipticLongitude': de_place['eclipticLongitude'],
                'moonEclipticLatitude': de_place['moonEclipticLatitude'],
                'swissZenithLatitude': swiss_place['zenithLatitude'],
                'swissZenithLongitudeEast': swiss_place['zenithLongitudeEast'],
                'swissEclipticLongitude': swiss_place['eclipticLongitude'],
                'differenceArcseconds': place_arcseconds,
            },
            'elongationOneSecondBefore': before['elongation'],
            'elongationOneSecondAfter': after['elongation'],
            'neighborsUtc': [item['utc'] for item in sky_neighbors],
            'neighborSeparationSeconds': [item['separationFromEquinoxSeconds'] for item in sky_neighbors],
        },
        'meridian': {
            'positive': 'east',
            'modelDegreesEast': model_longitude_east,
            'previousModelDegreesEast': previous_model_longitude,
            'ephemerisDegreesEast': sky_meridian,
            'differenceArcseconds': (model_longitude_east - sky_meridian) * 3600.0,
            'swissDegreesEast': swiss_meridian,
            'methodDifferenceArcseconds': meridian_arcseconds,
        },
        'time': {
            'taiMinusUtcSeconds': scales['taiMinusUtcSeconds'],
            'dut1Seconds': scales['dut1Seconds'],
            'iersDeltaTSeconds': scales['deltaTSeconds'],
            'runtimeDeltaTSeconds': runtime_delta_t(adopted_equinox),
        },
        'tolerances': {
            'methodInstantSeconds': INSTANT_LIMIT_SECONDS,
            'methodMeridianArcseconds': MERIDIAN_LIMIT_ARCSECONDS,
            'preservePublishedInstantWithinSeconds': PRESERVE_LIMIT_SECONDS,
        },
        'ephemerides': {
            'primary': {
                'name': 'JPL DE440',
                'kernel': 'de440s.bsp',
                'coverage': '1849–2150 subset of DE440',
                'sha256': sha256(sky.path),
                'library': f'Skyfield {skyfield.__version__}',
                'frame': 'True ecliptic and equinox of date; IAU 2006 precession and IAU 2000A nutation',
            },
            'secondary': {
                'name': 'Swiss Ephemeris compressed JPL DE441',
                'files': ['sepl_18.se1', 'semo_18.se1'],
                'sha256': {
                    'sepl_18.se1': sha256(CACHE / 'sepl_18.se1'),
                    'semo_18.se1': sha256(CACHE / 'semo_18.se1'),
                },
                'library': f'pyswisseph {swisseph.version}',
                'frame': 'Ecliptic and equinox of date, nutation included; IAU 2006/2000A sidereal time from 1850 to 2050',
            },
            'relationship': 'DE440 and DE441 are both JPL development ephemerides. DE441 extends the lunar integration; over 2026 the planetary theories agree at the level checked here.',
            'agreement': {
                'equinoxSeconds': equinox_seconds,
                'moonSeconds': moon_seconds,
                'meridianArcseconds': meridian_arcseconds,
            },
        },
        'model': {
            'file': 'website/assets/earth-time.js',
            'supportedRange': {
                'start': '2010-01-01T00:00:00.000000Z',
                'end': '2050-12-31T23:59:59.000000Z',
            },
            'seriesRootUtc': series_root_iso,
            'truncationSeconds': truncation_seconds,
            'truncation': 'The embedded series reaches apparent longitude 0 earlier than this equinox. That root is a truncation of the series and is not Sun Orbit 0.',
            'placesAtAdoptedEquinox': {
                'de440ApparentSunDegrees': places['apparentSun'],
                'de440AstrometricSunDegrees': places['astrometricSun'],
                'de440GeometricSunDegrees': places['geometricSun'],
                'swissApparentSunDegrees': swiss_at_adopted['apparentSun'],
                'swissGeometricSunDegrees': swiss_at_adopted['geometricSun'],
                'modelApparentLongitudeDegrees': wrap360(model_solar_longitude),
            },
            'deltaT': 'The runtime polynomial is left unchanged. It sits several seconds above the IERS ΔT at this date, and retuning it would move every live reading.',
        },
        'conventions': {
            'observer': 'geocentric',
            'topocentric': False,
            'longitude': 'positive east',
            'angles': '[0, 360)',
            'apparentVersusGeometric': 'The adopted roots use apparent places. Geometric longitudes are recorded and are not the roots.',
        },
    }
    EPOCHS_PATH.write_text(json.dumps(document, indent=2) + '\n')
    print(f'Wrote {EPOCHS_PATH}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
