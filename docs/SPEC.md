# Natural System draft specification

Status: working draft. This document describes the core concepts used by the public browser demo. It can change as the standard develops.

## Representation

A cycle position is written as `TTT,PPP`, with three Tick digits and three Pulse digits. A Turn contains 1,000 Ticks and a Tick contains 1,000 Pulses. Readings wrap from `999,999` to `000,000`. The comma is a separator in this notation.

The cycle and the reference frame are part of the reading. For example, `Earth Local 500,000` means apparent solar noon at the chosen longitude. A globally unique timestamp format is a separate open design question.

## Earth

Earth Local follows apparent solar time. The browser and ReTime evaluate the same apparent solar model. They treat the device’s UTC as UT1, apply the same approximate ΔT for the Sun, and use the apparent solar hour angle at the chosen longitude:

```text
hour_angle = apparent_greenwich_sidereal_angle + longitude_east - sun_apparent_right_ascension
ticks      = ((hour_angle + 180°) mod 360°) × 1000 / 360°
pulse_index = floor(ticks × 1000)
```

Use a nonnegative modulo. The civil comparison on the site uses the visitor’s device timezone, including its current UTC offset. The Local solar reading follows the selected city or longitude.

Earth Universal uses the same calculation at the provisional reference meridian shared with ReTime. The model predicts the **March 2027 equinox** at `2027-03-20T20:23:31.030Z` and places apparent solar midnight at approximately `55.977699° E` at that instant. The prediction is a property of the model. The March 2026 start of the Season count is a separate reference.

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

A solar Orbit starts at the March equinox. The Northern Hemisphere Season model starts with Awakening, followed by Blooming, Release and Rest. The South uses the opposite phase on the same circle. The browser has two, four and eight reference points. Its season scene uses illustrative linear blending between adjacent phases.

Geographic direction conventions and the normative precision of the reference calculation are still in development.
