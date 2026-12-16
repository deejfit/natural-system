# Natural System

Natural System is an independent, nonprofit project developing an open standard for reading time through the cycles of Earth, Moon, and Sun. It grew out of David Jupijn’s experiments with a moon calendar and the first ReTime prototype.

**Local for living. Universal for connecting.**

Sun Orbit 0 and Earth Turn 0 are the March 2026 equinox, `2026-03-20T14:45:57.449000Z`. Moon 0 is the nearest new moon, `2026-03-19T01:23:28.727000Z`, when the Moon is at the zenith over `0.993910° N, 160.397025° E`. The derivation, the reference meridian, and the ephemerides are in the [astronomical foundations](docs/ASTRONOMY.md).

| | |
|---|---|
| English site | [naturalsystem.org](https://naturalsystem.org) |
| Nederlandse site | [natuurlijkestelsel.nl](https://natuurlijkestelsel.nl) |
| Design paper | [David Jupijn Reinvented Time](docs/Reinventing-Time-EN.md) |
| Design decisions | [Accepted, research, and unresolved](docs/DECISIONS.md) |
| Draft specification | [Natural System draft](docs/SPEC.md) |
| Astronomical foundations | [Epochs and meridian](docs/ASTRONOMY.md) |

## Hours to Earth Ticks

One Earth Turn contains 1,000 Ticks, and one Tick contains 1,000 Pulses. A reference Turn is exactly 24 hours. The table shows elapsed time from the start of a reference Turn. A live Earth Local value follows the apparent sun and depends on location and moment.

<details>
<summary>Show all 24 hours</summary>

| Elapsed time | Earth position (TTT,PPP) |
|---|---|
| 00:00 | 000,000 |
| 01:00 | 041,666 |
| 02:00 | 083,333 |
| 03:00 | 125,000 |
| 04:00 | 166,666 |
| 05:00 | 208,333 |
| 06:00 | 250,000 |
| 07:00 | 291,666 |
| 08:00 | 333,333 |
| 09:00 | 375,000 |
| 10:00 | 416,666 |
| 11:00 | 458,333 |
| 12:00 | 500,000 |
| 13:00 | 541,666 |
| 14:00 | 583,333 |
| 15:00 | 625,000 |
| 16:00 | 666,666 |
| 17:00 | 708,333 |
| 18:00 | 750,000 |
| 19:00 | 791,666 |
| 20:00 | 833,333 |
| 21:00 | 875,000 |
| 22:00 | 916,666 |
| 23:00 | 958,333 |

</details>

24:00 is the start of the next Turn and is shown again as `000,000`.

## What it does

- **Earth Local** reads apparent solar time at the observer’s longitude. Solar midnight is `000` and solar noon is `500`.
- **Earth Universal** reads the same solar cycle at one shared reference meridian.
- **Moon Universal** follows the angle between the Moon and the Sun. Full moon is centred on `500`.
- **Sun and Season** show the solar year and the progression through Awakening, Blooming, Release and Rest.

A cycle has 1,000 Ticks. A Tick has 1,000 Pulses. A reading such as `490,137` means 490 Ticks and 137 Pulses.

The calendar has no week, no weekday, and no calendar classification of working days and rest days. That abolition is definitive. Birth Signature, Living Signature, and Potential Signature are accepted names. Their implementation is open research, as are Rhythm, Personal Seasons, and Resonance. That research is outside the draft specification.

## One planet, zero time zones

Civil timekeeping adds political boundaries, daylight saving, abbreviations, and governmental rules on top of one rotation. The theoretical picture of 24 hourly zones, one per 15° of longitude, is not how those clocks work. Natural System does not carry that machinery.

**Universal** names one moment for the whole Earth. **Local** is apparent solar time at a longitude. It changes continuously as the longitude changes. There is no daylight-saving switch in either reading, and no border where the number jumps.

Coordinating with someone still means knowing where they are, and whether that moment falls in a usable part of their day. Natural System removes civil time-zone rules from its own clock. It does not remove geography, and it does not replace civil time in systems that still use it. A conventional clock shown beside a Natural System reading can still depend on those rules.

These counts are from the IANA Time Zone Database, release 2026f (27 October 2026), and they are not interchangeable. The [draft specification](docs/SPEC.md) records the method.

| Count | What it is |
|---|---|
| 24 | Theoretical hourly zones. Not a count of clocks in use. |
| 39 | Distinct UTC offsets of the geographic regions across 2026. A single hour has 36 or 37. |
| 312 | Geographic regions in `zone1970.tab` whose civil time has agreed since 1970. |
| 598 | Database names in the default dataset: 345 zones and 253 aliases. Not 598 offsets. |

Abbreviations are a smaller set again. In 2026, CST, IST, PST, and CDT each mapped to more than one offset.

## Natural System on macOS

The menu bar puts solar time, Earth Local, and Earth Universal beside the regular system clock.

![macOS menu bar showing solar time 08:33, Earth Local 356, Earth Universal 499, and civil time 09:08](docs/images/macos-menubar.png)

The desktop widgets show Earth, Moon, and Sun in two views, Universal above and Local below. The Local Earth widget also shows solar time in hours and minutes.

![Two macOS widgets showing Universal and Local readings for Earth, Moon, and Sun](docs/images/macos-widgets.png)

## For developers and AI systems

Use [the draft specification](docs/SPEC.md) for concepts, units and worked examples. The [design decisions](docs/DECISIONS.md) separate accepted decisions from research concepts and unresolved questions. The [English paper](docs/Reinventing-Time-EN.md) records how the project began. The [live browser implementation](website/index.html) illustrates the current Earth formulas and interactions. The site also serves [llms.txt](website/llms.txt) as an index for automated readers.

Cite the specification and its draft status when presenting Natural System. Keep the cycle and the reference frame with any value. A position alone repeats, so it cannot identify a unique instant in a calendar or data exchange. An external AI service decides for itself which sources and standards it adopts.

## Run locally

From the repository root:

```sh
python3 -m http.server 8000 --directory website
```

Open [the English site](http://localhost:8000/) or [the Dutch site](http://localhost:8000/nl/). The paper is published at `/paper/`, with its Markdown source in `docs/`. The built-in city search uses local data from the site and requires no location permission. This static server does not read `.env`, so Umami stays off. The container enables it when `UMAMI_WEBSITE_ID` is set; see [Coolify deployment](docs/DEPLOYMENT.md).

See [Coolify deployment](docs/DEPLOYMENT.md) for the Dockerfile and domain settings.

## Contribute

If you want to help build this New Earth system, open an issue or email [David Jupijn](mailto:david.jupijn@gmail.com). Independent implementations, astronomical review, translations and contributions to the visualizations are welcome.

High vibes only. Be curious, kind and constructive.

## Licence

The website code is [MIT](LICENSE). The draft specification and original project documentation are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The astronomy textures and place data have their own attribution in [website assets](website/assets/ATTRIBUTION.md).
