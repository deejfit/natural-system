# Astronomical foundations

This file records the instants and the meridian that start the Natural System cycles, and the ephemerides that fixed them. The machine-readable copy is [website/assets/epochs.json](../website/assets/epochs.json). The browser series in [website/assets/earth-time.js](../website/assets/earth-time.js) keeps one inline copy of the adopted equinox because the static page does not load JSON. Tests reject a divergence.

The adopted equinox is a precision correction of the same March 2026 equinox. It is not a new origin.

## Origins

Three readings share two instants.

| Origin | Adopted UTC | What crosses zero |
|---|---|---|
| Sun Orbit 0 and Earth Turn 0 | `2026-03-20T14:45:57.449000Z` | Apparent geocentric ecliptic longitude of the Sun, equinox of date, northward through 0° |
| Moon 0 | `2026-03-19T01:23:28.727000Z` | Apparent geocentric ecliptic longitude of the Moon minus the Sun, increasing through 0° |

Moon 0 is the new moon closer to the equinox than the new moons of February 2026 and April 2026. The February new moon is 31.11 days earlier. The March new moon is 1.557 days earlier. The April new moon is 27.88 days later.

Earth Turn 0 is the same instant as Sun Orbit 0. At that instant Earth Universal reads `000,000` on the reference meridian of the browser series.

## Comparison

Both reductions were solved without using the published timestamps as inputs. The primary result is JPL DE440 through Skyfield. The second result is the Swiss Ephemeris compression of JPL DE441. DE440 and DE441 are both JPL development ephemerides. DE441 extends the lunar integration. Over 2026 the two reductions are one lineage checked twice, not two unrelated theories.

The gate was 2 seconds on an instant and 1 arcsecond on the meridian, evaluated at one shared instant. Earth rotation moves the midnight meridian by about 15.041 arcseconds per second, so meridians taken at two different solutions are not compared raw. A second check removes that rotation and still asks for 1 arcsecond.

| Quantity | Previously published | DE440 | Swiss DE441 | Difference | Adopted |
|---|---|---|---|---|---|
| Equinox | `2026-03-20T14:46:00.000000Z` | `2026-03-20T14:45:57.449123Z` | `2026-03-20T14:45:57.447996Z` | 1.13 ms between methods; 2.551 s earlier than the previous instant | `2026-03-20T14:45:57.449000Z` |
| Meridian | `140.356581° E` at the previous instant | `140.361014° E` | `140.361014° E` | 0.00013 arcseconds between methods | Model meridian `140.367213° E` |
| New moon | No numeric instant | `2026-03-19T01:23:28.727222Z` | `2026-03-19T01:23:28.726659Z` | 0.56 ms | `2026-03-19T01:23:28.727000Z` |

The adopted instants are the DE440 roots rounded to the nearest millisecond. That rounding leaves 0.121 ms on the equinox and 0.241 ms on the new moon. The previous instant stayed in force only if the new root fell within 0.5 s. It was 2.551 s earlier, so the equinox moved. The model meridian moved with it.

## Julian Dates

Julian Dates below belong to the adopted instants. Each column is labeled by its time scale.

Sun Orbit 0 and Earth Turn 0, `2026-03-20T14:45:57.449000Z`:

| Scale | Julian Date |
|---|---|
| UTC | 2461120.115248252 |
| UT1 | 2461120.11524891 |
| TT | 2461120.116048993 |
| TDB | 2461120.1160490112 |

Moon 0, `2026-03-19T01:23:28.727000Z`:

| Scale | Julian Date |
|---|---|
| UTC | 2461118.557971377 |
| UT1 | 2461118.5579720554 |
| TT | 2461118.558772118 |
| TDB | 2461118.5587721365 |

No leap second is in force. TAI−UTC is 37 s, so TT−UTC is 69.184 s. At the equinox, UT1−UTC is +0.056868 s and the IERS ΔT, TT−UT1, is 69.127 s.

## Reference meridian

Longitude is positive east and is reported in (−180°, 180°]. The ephemeris meridian is the east longitude where the apparent Sun is on the lower meridian at the adopted instant:

```text
λ = ((12h − GAST + α) mod 24h) × 15°
```

GAST is Greenwich apparent sidereal time at UT1. α is the apparent right ascension of the Sun, equinox of date. Both libraries give 140.361014° E. The residual is 0.00013 arcseconds.

The browser does not use that geographic value directly. Its meridian is the longitude at which [earth-time.js](../website/assets/earth-time.js) reads Earth Universal `000` at the adopted instant. That model meridian is 140.367213° E. It lies 22.31 arcseconds east of the ephemeris meridian. The offset is the truncation of the series and of its sidereal formula. Replacing the model meridian with the ephemeris meridian would make the browser read something other than `000` at the epoch.

At the previous instant the same series gave 140.356581° E. Evaluating it 2.551 s earlier moves that midnight longitude 38.27 arcseconds east, to 140.367213° E. The shift is a consequence of the corrected instant. It is not a new geographic convention.

## Frames

The adopted roots use apparent geocentric places. They are not topocentric. Skyfield forms the true ecliptic and equinox of date with IAU 2006 precession and IAU 2000A nutation. Swiss Ephemeris uses the ecliptic and equinox of date, including nutation, and IAU 2006/2000A sidereal time from 1850 to 2050. Angles are wrapped to [0°, 360°).

At the adopted equinox the apparent solar longitude is the root, so it sits on 0° within the millisecond rounding. The geometric longitude, without aberration, is 0.005717°. That is 20.58 arcseconds, almost all of it the annual aberration of the Sun. Light time at this instant changes the Sun’s ecliptic longitude by about 0.003 arcseconds: during the 497 s of light travel the Sun’s barycentric motion is small. The geometric longitude is recorded and is not the root.

## Browser series

The series in `earth-time.js` is a Meeus-style low-precision solar model. It is the continuous model the browser evaluates. It is not the definition of the epoch.

At the adopted equinox the series reads an apparent longitude of 0.006536°, about 23.5 arcseconds. Its own crossing of longitude 0 falls at `2026-03-20T14:36:29.138230Z`, 568.3 s earlier. That root is the truncation of the series. It is not Sun Orbit 0, and it must not be solved again for each implementation.

The series treats a UTC timestamp as UT1. Its ΔT polynomial is

```text
ΔT = 62.92 + 0.32217 y + 0.005589 y²
```

with `y` the year minus 2000, and the year carrying the half-month term used in the file. At this equinox the polynomial gives 75.202 s, which is 6.075 s above the IERS ΔT of 69.127 s. The polynomial stays as it is. Retuning it would move every live reading.

The supported range of this browser implementation is `2010-01-01T00:00:00.000000Z` through `2050-12-31T23:59:59.000000Z`. The node tests sample that interval. Outside it, keep these epoch constants and use an ephemeris rather than the series.

The position formulas used by the browser are

```text
hour_angle = apparent_greenwich_sidereal_angle + longitude_east − sun_apparent_right_ascension
ticks      = ((hour_angle + 180°) mod 360°) × 1000 / 360°
```

Sun-orbit fraction `000` is the difference of apparent longitude from the longitude at the adopted equinox. It is not the distance from the series root. Turn and orbit indexes unwrap that phase across the epoch, including negative indexes before it. They are not a combined timestamp. A globally unique timestamp format remains an open design question.

## Moon

Between new moons, Moon Universal is the apparent geocentric elongation of the Moon from the Sun, on the same 1,000-Tick circle. It is `000` at Moon 0. One second before the adopted new moon the DE440 elongation is negative. One second after, it is positive.

At `2026-03-19T01:23:28.727000Z` the apparent Moon is at the zenith over 0.993910° N, 160.397025° E. That is the geocentric overhead point: latitude is the apparent declination, and east longitude is the apparent right ascension minus Greenwich apparent sidereal time. The Moon and the Sun share apparent ecliptic longitude 358.451385°. The Moon stands 1.754496° north of the ecliptic. Swiss Ephemeris agrees with DE440 on this place to 0.00031 arcseconds.

The homepage Moon control remains an illustration. This verification adds no lunar series to the browser. Moon Orbit and the 18.6-year nodal cycle are out of scope.

The new moons solved in the first half of 2026, and their separation from the equinox, are:

| UTC | Separation |
|---|---|
| 2026-01-18 19:51:59 | 60.79 days earlier |
| 2026-02-17 12:01:09 | 31.11 days earlier |
| 2026-03-19 01:23:29 | 1.557 days earlier |
| 2026-04-17 11:51:48 | 27.88 days later |
| 2026-05-16 20:01:03 | 57.22 days later |

## Ephemerides

Primary: Skyfield 1.55 and the JPL kernel `de440s.bsp`, the 1849–2150 subset of DE440. The short kernel supplies the apparent place, so the full DE441 kernel was not required. SHA-256: `c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2`.

Second: pyswisseph 2.10.03 with `sepl_18.se1` and `semo_18.se1` from the Swiss Ephemeris repository. Those files are the 1800–2399 compression of JPL DE441 described by the Swiss Ephemeris documentation. SHA-256 of `sepl_18.se1`: `9f057b316b1890a7f9340d0bf92db96edbab4939dbcc54762b62f6a70a059eb0`. SHA-256 of `semo_18.se1`: `1ca07bd67c24374d77226180c20a4f9996cba013697894810518e7eb582ca4f7`.

UT1 comes from the IERS `finals2000A.all` series as read by Skyfield. Swiss sidereal time is evaluated at that same UT1. Positions are evaluated at TT.

## Rerun

From the repository root, with an interpreter that can import the packages in [requirements-verify.txt](../requirements-verify.txt):

```text
python3 -m venv .venv
.venv/bin/pip install -r requirements-verify.txt
.venv/bin/python scripts/verify_epochs.py
```

The script downloads `de440s.bsp`, the two Swiss files, and the IERS finals into `~/.cache/natural-system-ephemeris`, or into the directory in `NS_EPHEMERIS_CACHE`. It writes `website/assets/epochs.json` only when the methods agree. If they differ by more than 2 seconds or 1 arcsecond, it leaves the file unwritten and exits with status 2. The default `node` tests do not run this script and do not download ephemerides.
