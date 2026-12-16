# Natural System draft specification

Status: working draft. This document describes the core concepts used by the public browser demo. It can change as the standard develops.

Accepted decisions, design principles, research concepts, and unresolved questions are recorded in [Design decisions](DECISIONS.md). This specification does not adopt the research concepts there. Rhythm, Personal Seasons, Resonance, and Personal Signatures have no formulas here.

## Representation

A cycle position is written as `TTT,PPP`, with three Tick digits and three Pulse digits. A Turn contains 1,000 Ticks and a Tick contains 1,000 Pulses. Readings wrap from `999,999` to `000,000`. The comma is a separator in this notation.

The cycle and the reference frame are part of the reading. For example, `Earth Local 500,000` means apparent solar noon at the chosen longitude. A globally unique timestamp format is a separate open design question.

The `000`–`999` Tick scale is a position in an astronomical cycle. It is not a scale of human development.

## Calendar scope

**Accepted decision.** Natural System has no week. The calendar does not include seven-day weeks, fixed-length weeks of any other duration, weekday names, weekends, working days and non-working days as calendar classifications, predetermined rest days, or collective schedules of activity and recovery imposed by the calendar. It also does not include an artificial recurring subdivision of a Moon without a demonstrated natural foundation.

No replacement unit is defined. People and organizations may keep their own recurring schedules and shared appointments outside this calendar. The full statement, together with the accepted design principles, is in [Design decisions](DECISIONS.md).

## Earth

Earth Local follows apparent solar time. The browser and ReTime evaluate the same apparent solar model. They treat the device’s UTC as UT1, apply the same approximate ΔT for the Sun, and use the apparent solar hour angle at the chosen longitude:

```text
hour_angle = apparent_greenwich_sidereal_angle + longitude_east - sun_apparent_right_ascension
ticks      = ((hour_angle + 180°) mod 360°) × 1000 / 360°
pulse_index = floor(ticks × 1000)
```

Use a nonnegative modulo. The civil comparison on the site uses the visitor’s device timezone, including its current UTC offset. The Local solar reading follows the selected city or longitude.

Earth Universal uses the fixed **March 2026 origin**, `2026-03-20T14:45:57.449000Z`. At that instant it reads `000,000`. This is a precision correction of the same equinox. The browser series places the reference meridian at `140.367213° E`, the longitude where that series reads apparent solar midnight at the origin. Implementations must use this fixed instant and the same solar model, rather than independently predicting a different equinox instant or solving the series for its own longitude root. The Season count also starts at this instant. A 2027 Universal origin is superseded and must not be used. The ephemeris solution, the Julian Dates, and the difference between the model meridian and the ephemeris meridian are in [Astronomical foundations](ASTRONOMY.md).

## Civil time

Natural System does not define time zones, UTC offsets, daylight-saving transitions, or time-zone abbreviations. Earth Local and Earth Universal stay on the astronomical model above. A civil timestamp is a different system.

Converting a Natural System reading to legal time is interoperability. It may use the IANA Time Zone Database, including historical rules and rules that governments later change. An implementation of Natural System does not need that database. An implementation that also displays a civil clock does.

Knowing someone’s location, and whether a moment falls in a usable part of their day, is still required when people coordinate. Universal does not infer availability.

The theoretical model of 24 hourly zones, one per 15° of longitude, does not describe civil time in use. No region in `zone1970.tab` uses UTC−12:00 during 2026. The offsets observed that year run from UTC−11:00 to UTC+14:00 and include offsets of 30 and 45 minutes.

The counts below are from IANA Time Zone Database release 2026f, released 2026-10-27. Names are from the default dataset, excluding the optional `backzone` file. Offsets and abbreviations are hourly samples through calendar year 2026 of the regions named in `zone1970.tab`.

| Count | What it counts | What it does not count |
|---|---|---|
| 24 | Theoretical hourly zones of 15° | Clocks, offsets, or database entries |
| 39 | Distinct UTC offsets used by the 312 geographic regions at some hour of 2026 | Offsets in use together. Hourly samples show 36 or 37 at once |
| 312 | Rows in `zone1970.tab`: geographic regions whose civil timestamps have agreed since 1970. The default dataset has the same 312 geographic Zone entries | UTC offsets. Also not the coarser present-day grouping |
| 91 | Rows in `zonenow.tab`: sets of clocks the release predicts will agree from then on | Regions whose clocks differed between 1970 and the release |
| 418 | Rows in `zone.tab`, the older table, with one row per region per country | Distinct offsets, or distinct regions since 1970 |
| 598 | Names in the default dataset: 345 Zone entries and 253 Link aliases | 598 different offsets. The Zone entries are the 312 geographic regions, 28 `Etc/` fixed offsets, `Factory`, and the four POSIX legacy names `EST5EDT`, `CST6CDT`, `MST7MDT`, and `PST8PDT` |
| 47 | Alphabetic abbreviations observed as `tzname` during 2026 | Unique identifiers. CST mapped to UTC−06:00, UTC−05:00, and UTC+08:00. IST mapped to UTC+01:00, UTC+02:00, and UTC+05:30. PST mapped to UTC−08:00 and UTC+08:00. CDT mapped to UTC−05:00 and UTC−04:00 |
| 107 | Geographic regions with a daylight-saving offset at least once in 2026 | A feature of Natural System |

Implementations must not invent Natural System time zones to stand in for these offsets, and must not treat a civil abbreviation as a longitude.

## Moon Universal

The position follows the directed difference in apparent ecliptic longitude between Moon and Sun. Moon 0, the new moon nearest the March 2026 equinox, is `2026-03-19T01:23:28.727000Z`. At that instant the apparent Moon is at the zenith over `0.993910° N, 160.397025° E`, and the Moon and the Sun share apparent ecliptic longitude `358.451385°`. On the 1,000-Tick scale:

| Tick | Astronomical phase |
|---|---|
| `000` | New moon |
| `250` | First quarter |
| `500` | Full moon |
| `750` | Last quarter |

The illustrative website labels `490–510` as Full moon and `990–010` as New moon across the cycle boundary. These ranges are display conventions.

## Sun and Season

A solar Orbit starts at the March equinox. The Northern Hemisphere Season model starts with Awakening, followed by Blooming, Release and Rest. The South uses the opposite phase on the same circle. The browser has two, four and eight reference points on this solar circle. Its season scene uses illustrative linear blending between adjacent phases.

This Season model reads the solar year. Personal Seasons in the design decisions are a separate research concept and are not part of this model.

The reference instants and the reference meridian are specified in [Astronomical foundations](ASTRONOMY.md). Geographic direction conventions, and a notation that combines the cycle counts into one timestamp, are still open.
