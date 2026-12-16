# Natural System design decisions

Status: working record. This document states what the project has accepted, what it is researching, and what remains unresolved. It defines no calculations and no application behaviour.

The [draft specification](SPEC.md) remains the description of the Earth, Moon, and Sun readings used by the public browser demo. The [astronomical foundations](ASTRONOMY.md) record the epoch instants and the reference meridian. The [design paper](Reinventing-Time-EN.md) remains the origin account. Decisions already recorded there stay in force.

## How to read a label

| Label | Meaning |
|---|---|
| **Accepted decision** | In force. Later documents and implementations follow it. |
| **Accepted direction** | The aim is accepted. The implementation is not. |
| **Research concept** | Under exploration. Not a specification, and not something to build as if it were. |
| **Unresolved** | No accepted answer yet. |

| Topic | Standing |
|---|---|
| Abolition of the week | Accepted decision. Definitive. |
| No civil time zones | Accepted decision. |
| Design principles | Accepted decision. |
| Rhythm | Accepted direction. Implementation unresolved. |
| Personal Seasons | Research concept. Experimental. |
| Resonance | Research concept. |
| Personal Signatures | Accepted terminology. Implementation unresolved. |
| Human Design and Dreamspell | Inspiration only. Not adopted as a foundation. |
| Visualization and numerical representation | Research. Numerical form unresolved. |
| Where the research stands | Accepted account of the items above. |

## Preserved decisions

These earlier decisions stay accepted. This record does not reopen them.

- A cycle position is written `TTT,PPP`. A cycle contains 1,000 Ticks. A Tick contains 1,000 Pulses.
- Earth Local follows apparent solar time. Solar midnight is `000`. Solar noon is `500`.
- Earth Universal uses the fixed March 2026 origin, `2026-03-20T14:45:57.449000Z`. This is a precision correction of that same equinox, previously published as `2026-03-20T14:46:00.000000Z`. It is not a new origin. A 2027 Universal origin is superseded and is not used.
- Moon Universal follows the angle between the Moon and the Sun. New moon is `000`, first quarter `250`, full moon `500`, and last quarter `750`. Moon 0 is the nearest new moon, `2026-03-19T01:23:28.727000Z`, with the Moon at the zenith over `0.993910° N, 160.397025° E`.
- A solar Orbit starts at the March equinox. In the Northern Hemisphere the solar Season model is Awakening, Blooming, Release, and Rest. The Southern Hemisphere uses the opposite phase on the same circle.
- Local is for living. Universal is for connecting. A reading keeps its cycle and its reference frame.
- Natural System has no civil time zones. Earth Local changes continuously with longitude. Earth Universal is one shared reference. Civil-time rules stay outside the system, available only when interoperating with civil clocks.

Solar Season in the specification is a reading of the year. Personal Seasons, below, are a separate research concept. Shared words do not merge the two.

Items already left open stay open: a globally unique timestamp format, the notation that combines independent cycle counts, and geographic direction conventions. The March 2026 reference calculation is specified in [Astronomical foundations](ASTRONOMY.md). The design paper’s working names for geographic position — Arcs, East Position, and North Position — are not accepted standards in this record.

## Accepted decisions

### Abolition of the week

**Accepted decision.** Definitive.

Natural System abandons the conventional week. The calendar does not contain:

- seven-day weeks
- fixed-length weeks of any other duration
- weekdays and weekday names
- weekends
- working days and non-working days as calendar classifications
- predetermined rest days
- collective schedules of activity and recovery imposed by the calendar
- artificial recurring subdivisions of a Moon without a demonstrated natural foundation

The Gregorian calendar contains a week. That is not a reason to invent a replacement unit. Activity, work, creativity, rest, and recovery proceed without a predetermined calendar structure.

Individuals and organizations may still create their own recurring schedules and shared appointments. Those arrangements belong to the people who make them. They are outside the calendar.

The design paper describes setting weeks aside in order to look at Earth, the Moon, and the Sun. This decision closes that question. Removing the week does not create an obligation to put something in its place.

### Design principles

**Accepted decision.**

- Nature defines the system, not the other way around.
- Do not introduce a cycle simply because a previous system had one.
- Do not assume a natural rhythm requires a fixed duration.
- Activity and recovery do not need to occupy entire Turns.
- Do not impose identical activity and recovery patterns on every individual.
- Standardize the language, not the individual.
- Describe natural phenomena before assigning meaning.
- Do not force natural phenomena into an arbitrary numerical scale.
- Distinguish astronomical calculations, symbolic interpretations, and empirically validated observations.

### No civil time zones

**Accepted decision.**

Natural System does not include political time zones, daylight-saving adjustments, time-zone abbreviations, or governmental changes to civil clocks.

Earth Local follows apparent solar time at a longitude and changes continuously as that longitude changes. Earth Universal is one shared reference for the same moment. Neither reading jumps at a political boundary.

People coordinating still need a location, and a sense of whether a moment falls in a usable part of someone’s day. The system does not supply availability. It also does not replace civil time where law and custom still use it. Converting a Natural System reading to a civil timestamp may require an external source such as the IANA Time Zone Database. That source is not part of Natural System, and its rules are not a unit of this system.

The draft specification records the counts that keep geographic regions, UTC offsets, abbreviations, and database names distinct. Those counts describe civil time.

### Personal Signature terminology

**Accepted decision** for the three names and the distinctions in this section. How any Signature is derived, measured, or shown is unresolved. Implementation remains open research.

**Birth Signature.** The proposed original configuration, or starting point. Whether it can be reliably derived from astronomical birth data is an open research question. Birth is a starting point, not a boundary.

**Living Signature.** The current configuration. Experience, choice, development, adaptation, and circumstance shape it. It changes throughout life.

**Potential Signature.** Potential an individual may develop or access. It is not a prescribed aspiration, an obligation, a fixed destination, or a predetermined maximum. It must allow continued development and the emergence of previously unknown capabilities.

**Potential Signature** replaces **Optimal Signature** and **Aspirational Signature**. Those two names are superseded and are not used.

### Inspirational systems

**Accepted decision.** Human Design and Dreamspell are not foundations of Natural System.

Both have been explored as inspiration. A structure from either may suggest an idea: a multidimensional profile, a symbolic classification, or a temporary activation. Exploration stops there. Neither system is adopted.

Personal and energetic interpretations are not presented as scientifically established facts. An experimental mapping becomes an official specification only after further research accepts it. Previous Birth Signature calculation prototypes are not accepted calculation standards.

## Accepted direction

### Rhythm

**Accepted direction. Implementation unresolved.**

Rhythm is a way of understanding natural and personal patterns. It is not a calendar unit, and it is not a replacement for the week.

Three perspectives are envisioned:

- **Universal Rhythm.** Planetary and astronomical patterns shared globally.
- **Local Rhythm.** Environmental patterns specific to a location.
- **Personal Rhythm.** Patterns specific to an individual.

No calculation, duration, phase structure, or classification is accepted. Rhythm does not automatically become a fixed calendar cycle. Whether it needs any calendar expression at all remains open.

## Research concepts

The following is exploration. It is outside the draft specification. Nothing here is a formula to implement.

### Personal Seasons

**Research concept.** Experimental.

Eight qualities are being explored: Awakening, Exploration, Creation, Expression, Integration, Release, Rest, and Renewal.

The list is not an accepted set. Qualities in it are not established as sequential, mutually exclusive, equally distributed, or tied to fixed durations. Several qualities may be present at once, at different intensities. The number of qualities, their names, their definitions, and any calculation remain open.

The solar Season in the specification — Awakening, Blooming, Release, and Rest on the solar Orbit — is a different reading. Personal Seasons do not replace it.

### Resonance

**Research concept.**

Resonance is a possible relationship between Universal Rhythm, Local Rhythm, and Personal Rhythm. The question is how environmental conditions and individual patterns interact. The inquiry does not prescribe how a person should feel or behave.

Interactions being considered are alignment, amplification, complementarity, and contrast. No Resonance Engine exists in the standard, and no calculation method is accepted.

### Visualization and numerical representation

**Research concept.** The numerical form is unresolved.

Radar charts, also called spider graphs, are being explored as a way to visualize and compare Birth, Living, and Potential Signatures.

No scale is accepted. The open investigations are:

- a normalized scale
- a percentage of accessible personal potential
- an open-ended scale
- separate measurements for capacity, utilization, and desire

The astronomical `000`–`999` scale belongs to cycles of Earth, Moon, and Sun. It does not automatically become a scale of human development. Human potential has no accepted natural upper boundary.

## Unresolved questions

An open question is not a decision.

- **Rhythm.** Calculation, duration, phase structure, and classification are all open. A fixed cycle is not assumed.
- **Personal Seasons.** Number, names, definitions, and calculation methods are open. The eight qualities above are a research list.
- **Resonance.** No engine and no method. Which interactions can be observed, rather than prescribed, is open.
- **Birth Signature.** Reliable derivation from astronomical birth data is an open research question. Existing prototypes are not standards.
- **Living Signature and Potential Signature.** How either is observed, recorded, or revised is open. Potential Signature stays open to development that cannot yet be named.
- **Numerical representation.** Normalized, percentage, open-ended, and split measures of capacity, utilization, and desire are all unresolved. None is selected.
- **Already open in the specification and the design paper.** A globally unique timestamp; notation that combines independent cycle counts; geographic direction conventions; normative precision of the reference calculations; final geographic names.

## Research status

**Accepted decision** about the state of the work.

Abolition of weeks, weekdays, weekends, and calendar-imposed working and rest days is definitive.

Implementation of Rhythm, Personal Seasons, Resonance, and Personal Signatures remains open research. The standard introduces no premature replacement for the week or for any other structure that has been removed.

Uncertainty stays visible in this record. An artificial structure may be removed before anyone knows whether a natural alternative is necessary.
