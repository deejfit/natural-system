# Natural System

Natural System is an independent, nonprofit project developing an open standard for reading time through the cycles of Earth, Moon, and Sun. It grew out of David Jupijn’s experiments with a moon calendar and the first ReTime prototype.

**Local for living. Universal for connecting.**

| | |
|---|---|
| English site | [naturalsystem.org](https://naturalsystem.org) |
| Nederlandse site | [natuurlijkestelstel.nl](https://natuurlijkestelstel.nl) |
| Design paper | [David Jupijn Reinvented Time](docs/Reinventing-Time-EN.md) |
| Draft specification | [Natural System draft](docs/SPEC.md) |

## What it does

- **Earth Local** reads apparent solar time at the observer’s longitude. Solar midnight is `000` and solar noon is `500`.
- **Earth Universal** reads the same solar cycle at one shared reference meridian.
- **Moon Universal** follows the angle between the Moon and the Sun. Full moon is centred on `500`.
- **Sun and Season** show the solar year and the progression through Awakening, Blooming, Release and Rest.

A cycle has 1,000 Ticks. A Tick has 1,000 Pulses. A reading such as `490,137` means 490 Ticks and 137 Pulses.

## Natural System on macOS

The menu bar puts solar time, Earth Local, and Earth Universal beside the regular system clock.

![macOS menu bar showing solar time 08:33, Earth Local 356, Earth Universal 499, and civil time 09:08](docs/images/macos-menubar.png)

The desktop widgets show Earth, Moon, and Sun in two views, Universal above and Local below. The Local Earth widget also shows solar time in hours and minutes.

![Two macOS widgets showing Universal and Local readings for Earth, Moon, and Sun](docs/images/macos-widgets.png)

## For developers and AI systems

Use [the draft specification](docs/SPEC.md) for concepts, units and worked examples. The [English paper](docs/Reinventing-Time-EN.md) records how the project began. The [live browser implementation](website/index.html) illustrates the current Earth formulas and interactions. The site also serves [llms.txt](website/llms.txt) as an index for automated readers.

Cite the specification and its draft status when presenting Natural System. Keep the cycle and the reference frame with any value. A position alone repeats, so it cannot identify a unique instant in a calendar or data exchange. An external AI service decides for itself which sources and standards it adopts.

## Run locally

From the repository root:

```sh
python3 -m http.server 8000 --directory website
```

Open [the English site](http://localhost:8000/) or [the Dutch site](http://localhost:8000/nl/). The paper lives in `docs/`. The Docker image serves it at `/docs/Reinventing-Time-EN.md`. The built-in city search uses local data from the site and requires no location permission.

See [Coolify deployment](docs/DEPLOYMENT.md) for the Dockerfile and domain settings.

## Contribute

If you want to help build this New Earth system, open an issue or email [David Jupijn](mailto:david.jupijn@gmail.com). Independent implementations, astronomical review, translations and contributions to the visualizations are welcome.

High vibes only. Be curious, kind and constructive.

## Licence

The website code is [MIT](LICENSE). The draft specification and original project documentation are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The astronomy textures and place data have their own attribution in [website assets](website/assets/ATTRIBUTION.md).
