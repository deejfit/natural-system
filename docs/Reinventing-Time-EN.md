# David Jupijn Reinvented Time

*How Natural System grew out of curiosity, personal experience, and the freedom to rethink everything.*

**David Jupijn**  
11 December 2026

*This paper is the origin account. Later design decisions, including the abolition of the week, are recorded in [Design decisions](DECISIONS.md). The draft specification is [SPEC.md](SPEC.md).*

I wanted to make an app that would let me live in rhythm with the Moon. As I worked on the design, more questions came up. What exactly is a month? When does a day begin? Why do we divide it into hours and minutes? And what happens if, at every step, you go back to the motion behind the choice you’re making?

Those questions were the beginning of Natural System.

It started small enough that I could build it right away. There’s now an app running on my phone and laptop. The project has a name, a domain, and a direction. Natural System is becoming an independent, international open standard. The software will be open source. Anyone can use it and build on it.

This is the story of how I got there. I asked questions, tried things out, adjusted the design, and kept building. Using AI thoughtfully helped me develop ideas and turn them into a working app in very little time. I could see what my choices meant as I was making them.

## It started with the Moon

The first version was called Moon Calendar. I wanted a calendar and a widget that would give the Moon a place in my everyday life. An app you could open to see where you were in its cycle.

One of my first decisions was that a new moon would mark the beginning of a new cycle. That would be day one. This immediately raised the question of how long a month should be. I wanted to follow the actual lunar cycle and let the Moon’s motion determine its length.

The full moon raised questions too. Could it always fall on day fourteen? What would happen to the design when the Moon’s motion and our count drifted apart?

I decided to let the Moon lead. The system had to accommodate what was actually happening. A new moon began a new cycle. The full moon had its own position within it.

That sounds like a small choice. For me, it changed the whole project. If I could do this with the Moon, I could take another look at the rest of the calendar too.

## Everything was open to question

Next came weeks, days, hours, and minutes. I wanted to find out what was left when I set those divisions aside for a moment and looked directly at Earth, the Moon, and the Sun.

That led to the idea of independent cycles. Earth has its daily motion relative to the Sun. The Moon has its cycle from new moon to new moon. The annual motion gives us another cycle. Each could have its own place in the same app.

A lunar cycle could carry on as a new annual cycle began. Each motion could keep its own rhythm.

The app grew with the idea. Moon Calendar had become too narrow a name for what I was making. ReTime became the working title. It captured what made the process fun. I was redesigning time by asking how I wanted to experience it myself.

I also started exploring seasons. They had a place in the design from early on. I wanted to come back to how many there should be and what each one would mean. The design could evolve as the app took shape.

## A position you can see

I chose a scale with a thousand steps per cycle. Those steps are called Ticks. Each Tick contains a thousand Pulses.

A position like `490,137` means 490 Ticks and 137 Pulses. Three digits are enough for a simple clock display, and the same scale lets you show more detail.

Earth, Moon, and Sun all use the same way of displaying their positions. Once you know how to read one, you can use it to follow the others.

A full Earth cycle is called a Turn. Moon follows a complete lunar cycle. The annual Sun cycle is called an Orbit. Each cycle has its own length and motion. Which cycle you’re looking at gives a Tick its meaning.

For Moon, I put the new moon at `000`, first quarter at `250`, full moon at `500`, and last quarter at `750`. The scale starts over at the next new moon. I’ll spell out the exact astronomical calculation in the specification.

What draws me to this is how simple it is to read. I can glance at a number and have a sense of where I am in a motion that’s bigger than my calendar.

## My place on Earth

Earth was the first part that actually worked on my iPhone. My own location became central to it.

I set `000` in Earth Local at local apparent solar midnight and `500` at local apparent solar noon. The chosen meridian determines the position.

In The Hague, that means something concrete to me. I can look at my phone, look outside, and connect the two. The number tells me something about the Sun’s daily motion relative to where I am.

I can choose how to use it. I could tie my morning routine to a particular Earth Local position, for example. I want to find out what it’s like to read my day that way.

I also looked at how the conventional clock should appear in the prototype. If you choose a different location, the conventional time shown alongside it should refer to that same place. That gives both readouts a common point of reference.

Once it worked, the idea became tangible. I could watch a position change, select another place, and notice which information I liked seeing. The app became part of the design process.

## Local and Universal

Using it for myself led to a second idea. Eventually, I wanted to be able to make plans with other people anywhere in the world.

For that I needed one shared value. Someone in The Hague and someone on the other side of the world should be able to point to the same Universal moment. Each person should also be able to see where that moment falls in their own local cycle.

That’s how Earth Local and Earth Universal became two perspectives within the same system.

> Local for living. Universal for connecting.

That line captures the direction the design took. Local is about my relationship to where I am. Universal lets me share a moment with someone else.

I kept asking questions here too. A position within a cycle comes around again. To make plans, you also need to know which cycle it belongs to. A complete Universal timestamp has to identify a single moment. Its exact format is still part of the design.

I wanted the Local or Universal selection to carry over when you switch from Earth to Moon or Sun. The proposed astronomical approach uses Earth’s centre as the Universal reference for Moon and Sun and the observer’s location as the Local reference. The details still need to be specified more precisely.

## The Earth has no time zones

Once Local and Universal were in place, I could see what they replaced.

The Earth turns. It does not mark hours off with borders. Civil time does that afterwards. There is a theoretical picture of 24 hourly zones, one for every 15° of longitude. The clocks people actually live by are a different collection: regions, offsets, abbreviations, daylight-saving dates, and rules that governments change.

I checked the public source that software uses, the IANA Time Zone Database, release 2026f. The categories are worth keeping apart. That release lists 312 geographic regions whose civil timestamps have agreed since 1970. The default dataset has 598 names once aliases are included. Across 2026 those regions use 39 different offsets from UTC, and a single hour uses 36 or 37 of them. Abbreviations are fewer. Some, including CST, IST, and PST, are used for more than one offset.

Natural System does not add its own version of that list. Earth Universal is one reading for a moment, wherever you stand. Earth Local follows the apparent Sun at a longitude, and it moves as the longitude moves. There is no daylight-saving switch in the reading, and no border where the number jumps.

I still need to know where another person is if I want to meet them in a part of the day that works for both of us. Universal does not guess that. It also does not abolish civil time in the rest of the world. When the prototype shows a conventional clock, that clock can still depend on the civil rules. Inside Natural System, those rules are not the clock.

## A shared starting point

Universal raised a simple question. Where does the system begin?

I chose March 2026 as the origin of Earth Universal, with the shared reference instant fixed at `2026-03-20T14:46:00Z`. At that moment, Universal is at `000`. The meridian experiencing apparent solar midnight at that instant becomes the prime meridian of the geographic system.

I cared about that connection. The origins of time and geographic position within NS belong together. When you’re designing a system from scratch, its parts can grow out of the same idea.

I had already worked out an initial way to number the individual cycles. I chose the March 2026 equinox for Orbit 0 and the nearest new moon for Moon 0. The Earth Universal origin is also in March 2026. The complete notation for combining the independent cycle counts remains an open design question.

That’s how the project grew. A choice that made sense at one stage later became part of something bigger. I could then revisit how those pieces fit together.

I used the same thousand-part scale for geographic angles. A full rotation contains a thousand Arcs. East Position and North Position became working names for the coordinates. East Position runs around the Earth from the new prime meridian. North Position runs from `000` at the South Pole through `250` at the equator to `500` at the North Pole.

I’m still working out the exact calculation, precision, and final names. The idea is to give time and place a relationship people can understand.

## Season begins with Awakening

I chose the March equinox as Season `000`. The first count begins at the March 2026 equinox. In The Hague, the circle begins with **Awakening**. At the same moment, the Southern Hemisphere is at **Release**.

In The Hague, the circle moves from Awakening through Blooming, Release, and Rest, then back to Awakening. Adjacent phases gradually blend into each other. I can display the same circle with two, four, or eight reference points. Two shows the opposite poles, Blooming and Rest. Four adds Awakening and Release. Eight gives each transition one more reference point.

## An app that fits into everyday life

I wanted to use this from the start, so an app and widgets were part of the idea from day one.

Earth, Moon, and Sun each have their own tab in the app. Your choice of Local or Universal carries over when you switch tabs. You can look at different cycles from the same perspective.

I worked out several widget layouts. There’s a small widget for one cycle, a wide horizontal widget with Earth, Moon, and Sun side by side, and a larger view that shows Local and Universal together. You can choose what appears in the settings.

The simple Earth widget shows three digits. The app has room for Pulses and more detail. I want to be able to use it the way I feel like using it, whether I’m taking a quick glance or following the precise position.

Using it remains important to me. I want to see how it changes the way I look at a day. I also want someone else to be able to install the app and find their own way of using it.

## From ReTime to Natural System

When I brought in geographic position, seasons, and future ways of finding direction, I could see how much of the design was coming together.

Natural System became the name for the whole thing. NS is the short form. ReTime was the working title under which the app and the idea took shape.

I registered naturalsystem.org as its home. I’m taking the project in a nonprofit direction. The standard is open, the software will be open source, and anyone can use it. I want others to be able to build their own applications with it.

My first goal is personal. I want to use it myself. Then I want to share what I’ve found and see what it can become with other people. A calendar for making plans in Universal is part of that future. Other apps, widgets, and ways of showing the cycles can grow out of it too.

I’ve deliberately saved a few things for later, including directions. I want to explore what a natural three-dimensional compass could look like. The Log Pose from *One Piece* is one inspiration I’ve mentioned for that idea.

Those questions can stay open while the first version becomes something people can use.

## Reinventing Time

When I thought about sharing Natural System publicly, the title *David Jupijn Reinvented Time* came to me. It felt right. It captures the freedom I felt when I started.

For me, that freedom means getting to explore how I want to live and what tools fit the way I live. That goes for my work and my daily rhythm. With Natural System, it takes a concrete form on my screen.

There’s still work to do. I want to define the calculations and notation more fully, keep developing the app, and see what works when other people use it. Clear names and principles give us room to learn from that experience.

The next time I look at Earth Local, I’ll see a position in Earth’s daily motion relative to the Sun. Someone somewhere else will see a different Local position. Universal lets us point to that same moment together.

That’s what I want to build and share.

**David Jupijn**  
[naturalsystem.org](https://naturalsystem.org)
