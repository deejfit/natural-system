# Natural System draft specification

Status: working draft. This document describes the core concepts used by the public browser demo. It can change as the standard develops.

## Representation

A cycle position is written as `TTT,PPP`, with three Tick digits and three Pulse digits. A Turn contains 1,000 Ticks and a Tick contains 1,000 Pulses. Readings wrap from `999,999` to `000,000`. The comma is a separator in this notation.

The cycle and the reference frame are part of the reading. For example, `Earth Local 500,000` means apparent solar noon at the chosen longitude. A globally unique timestamp format is a separate open design question.

## Earth

Earth Local follows apparent solar time. The web demo estimates it from UTC minutes, the equation of time and east-positive longitude:

```text
solar_minutes = (utc_minutes + equation_of_time_minutes + 4 × longitude_degrees) mod 1440
pulse_index   = floor(solar_minutes × 1000000 / 1440)
```

Use a nonnegative modulo. The civil comparison on the site uses the visitor’s device timezone, including its current UTC offset. The Local solar reading follows the selected city or longitude.

Earth Universal uses the same calculation at a shared meridian. The web demo uses the March 2026 equinox at minute precision, `2026-03-20T14:46:00Z`, to estimate the longitude experiencing apparent solar midnight at that instant. The demo gives about 140.35° east. Its result illustrates the reference convention. The paper preserves earlier design discussions, including the 2027 proposal.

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
