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

Earth Universal uses the fixed **March 2026 origin**, `2026-03-20T14:46:00.000Z`. At that instant it reads `000,000`. The apparent solar model places the reference meridian at approximately `140.356581° E`, where apparent solar midnight occurs at the origin. Implementations must use this same fixed instant and solar model, rather than independently predicting a different equinox instant. The Season count also starts in March 2026. A 2027 Universal origin is superseded and must not be used.

## Moon Universal

The position follows the directed difference in apparent ecliptic longitude between Moon and Sun. On the 1,000-Tick scale:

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

Geographic direction conventions and the normative precision of the reference calculation are still in development.
