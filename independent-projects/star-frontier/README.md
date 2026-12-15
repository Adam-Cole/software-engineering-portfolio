# Star Frontier

### An Interstellar Survival and Exploration Game

**Independent Software Engineering Project | Active Development**

![Language](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus)
![Data](https://img.shields.io/badge/Data-JSON-000000?logo=json)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Status](https://img.shields.io/badge/Status-Active_Development-orange)
![Release](https://img.shields.io/badge/Release-v0.3.0--alpha-green)
![License](https://img.shields.io/badge/License-Proprietary-lightgrey)

---

## Project Overview

**The comforts of civilized space are behind you. The unknown lies ahead.**

Star Frontier is an original science-fiction survival and exploration
game developed in C++17, inspired by the resource management,
decision-making, and emergent storytelling of the classic
*Oregon Trail*.

As captain of an interstellar spacecraft, you must lead an expedition
across 1,000 light-years of increasingly unexplored space in hopes
of reaching the distant colony of New Eden.

Prepare your ship, manage limited resources, trade with frontier
settlements, investigate mysterious discoveries, and survive the
unpredictable dangers of deep space. Every decision matters, from
the supplies you purchase before departure to the risks you take
when survival is uncertain.

Beyond the boundaries of civilized space lie abandoned spacecraft,
resource-rich worlds, wandering travellers, and strange anomalies
that defy explanation.

No two expeditions are quite the same, and reaching your destination
is never guaranteed.

The project serves as both a creative endeavour and a practical
application of software engineering principles, including modular
architecture, object-oriented programming, data-driven systems,
persistent application state, defensive programming, and iterative
development.

---

## Playable Development Build

**Version:** v0.3.0-alpha  
**Platform:** Windows x64  
**Release Date:** December 15, 2026  
**Release Type:** Public Development Preview

Star Frontier's first public playable alpha is available for
demonstration and evaluation purposes.

[![Download Star Frontier](https://img.shields.io/badge/Download-Star_Frontier-2EA44F?style=for-the-badge&logo=github)](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.3.0-alpha)

### Installation

1. Visit the release page using the download button above.
2. Download the Windows ZIP archive from the release assets.
3. Extract the entire archive into a folder of your choice.
4. Run `star-frontier.exe`.
5. Refer to the included `PLAYING.md` for gameplay instructions.

Keep the accompanying `data` directory alongside the executable.

The release package includes player documentation, a changelog,
software evaluation terms, and third-party licence notices.

### Development Notice

This is an early alpha release. Gameplay mechanics, difficulty,
resource balancing, content, and presentation remain under
active development.

The executable may not be digitally signed.

---

## Technical Documentation

Star Frontier's technical documentation provides insight into
the application's architecture, engineering decisions, testing
methodology, development history, and future plans.

| Document | Description |
|---|---|
| [Engineering Case Study (PDF)](docs/Star_Frontier_Engineering_Case_Study.pdf) | Professional overview of the project's engineering accomplishments |
| [Software Architecture](docs/ARCHITECTURE.md) | System design, component responsibilities, data flow, and architectural decisions |
| [Testing and Validation](docs/TESTING.md) | Playtesting, defect investigation, quality assurance, and regression testing |
| [Development Roadmap](docs/ROADMAP.md) | Completed milestones, current priorities, and future development objectives |
| [Development Log](DEVLOG.md) | Chronological record of implementation, technical challenges, and development progress |

These documents are maintained alongside the project to demonstrate
its ongoing technical evolution and software engineering practices.

---

## Gameplay Screenshots

The following screenshots showcase Star Frontier's
gameplay and console presentation throughout development.

### Main Menu

![Main Menu](screenshots/main-menu.png)

*Expedition selection and application initialization.*

### Expedition Navigation

![Checkpoint Arrival](screenshots/checkpoint-arrival.png)

*Arrival at Proxima Outpost during an active expedition.*

### Procedural Exploration — The Forgotten Garden

![The Forgotten Garden](screenshots/forgotten-garden.png)

*Data-driven encounters, player decisions, and resource recovery.*

### Environmental Hazard — The Glass Rain

![The Glass Rain](screenshots/glass-rain.png)

*Automatic navigation interruption and environmental hull damage.*

### Expedition Playtesting

![Expedition Playtest](screenshots/expedition-playtest.png)

*Evaluation of interacting gameplay and survival systems.*

> Screenshots were captured throughout development and
> may differ from the latest public release.

---

## Key Features

### Expedition and Navigation

- **Expedition Customization:** Choose your spacecraft, manage
  your starting credits, and outfit your ship according to your
  preferred survival strategy.

- **Multiple Spacecraft Classes:** Select from spacecraft with
  different cargo capacities, structural integrity, and
  purchasing costs.

- **Expedition Routes:** Travel through established checkpoints
  and frontier settlements toward the distant colony of New Eden.

- **Variable Propulsion:** Balance travel speed against fuel
  consumption and life-support requirements.

- **Autopilot Navigation:** Automate routine travel while
  retaining control over important expedition decisions.

### Resource Management and Trading

- **Resource Management:** Balance fuel, oxygen, food, water,
  spare parts, and limited cargo capacity.

- **Dynamic Trading Economy:** Visit frontier settlements with
  randomized commodity prices, shortages, surpluses, and
  limited inventories.

- **Resource Endurance:** Monitor how long remaining supplies
  can sustain travel and survival.

- **Cargo Jettisoning:** Discard supplies when necessary to
  accommodate more valuable resources.

- **Resource Warnings:** Receive colour-coded notifications
  as essential supplies approach dangerous levels.

### Exploration and Encounters

- **Exploration:** Venture beyond the established route in
  search of valuable resources and unexpected discoveries.

- **Random Encounters:** Experience a growing library of
  discoveries, hazards, opportunities, and mysterious
  anomalies with weighted outcomes.

- **Active Resource Scanning:** Search surrounding space
  for opportunities to replenish specific supplies.

- **Resource Harvesting:** Collect resources from natural
  deposits and other environmental discoveries.

- **Strategic Decision-Making:** Decide whether potential
  discoveries are worth the time, resources, and risks
  involved in investigating them.

### Spacecraft Maintenance and Survival

- **Hull Integrity:** Manage structural damage sustained
  during hazardous encounters.

- **Hull Repairs:** Consume spare parts to restore
  spacecraft integrity.

- **Emergency Survival:** Manage life-support resources
  when normal spacecraft travel becomes impossible.

- **Distress Beacons:** Attempt to obtain assistance when
  stranded in deep space.

- **Rescue Mechanics:** Experience uncertain rescue outcomes
  influenced by expedition circumstances.

- **Final Expedition Transmissions:** If your journey ends
  prematurely, leave behind a final message for those
  who may follow.

### Expedition Persistence

- **Save and Load:** Preserve an active expedition and
  resume it during a future application session.

- **Persistent Spacecraft State:** Restore resources,
  financial state, hull condition, propulsion settings,
  and expedition progress.

- **Persistent Encounter History:** Preserve relevant
  encounter history and repeatability restrictions.

- **Persistent Trading Markets:** Maintain station
  inventories and market conditions between sessions.

---

## Technical Overview

Star Frontier is developed in C++17 using a modular,
object-oriented architecture.

The application separates spacecraft management, navigation,
trading, encounter generation, persistence, maintenance,
emergency survival, and input handling into components
with distinct responsibilities.

A data-driven encounter system uses external JSON definitions
to describe encounters, selection weights, outcomes, resource
effects, eligibility conditions, and repeatability rules.

This allows much of the game's content to be expanded without
modifying or recompiling the core application.

### High-Level Architecture

```mermaid
flowchart TD
    UI[Console Interface]
    CTRL[Expedition Controller]
    SHIP[Spacecraft State]
    ROUTE[Route Management]
    ENC[Encounter Engine]
    TRADE[Trading System]
    CARGO[Cargo Management]
    HULL[Hull Maintenance]
    DISTRESS[Emergency Survival]
    SAVE[Save Manager]
    JSON[(JSON Gameplay Content)]
    STATE[(Persistent Save Data)]

    UI --> CTRL

    CTRL --> SHIP
    CTRL --> ROUTE
    CTRL --> ENC
    CTRL --> TRADE
    CTRL --> CARGO
    CTRL --> HULL
    CTRL --> DISTRESS
    CTRL --> SAVE

    ENC --> JSON
    ENC --> SHIP
    TRADE --> SHIP
    CARGO --> SHIP
    HULL --> SHIP
    DISTRESS --> SHIP

    SAVE --> SHIP
    SAVE --> ENC
    SAVE --> TRADE
    SAVE --> STATE
```

The diagram represents the application's conceptual system
relationships rather than an exact source-level dependency graph.

For a more detailed explanation of the architecture, see
[Software Architecture](docs/ARCHITECTURE.md).

---

## Software Engineering Highlights

Star Frontier demonstrates the practical application of
software engineering concepts beyond basic feature implementation.

| Engineering Concept | Application |
|---|---|
| Object-Oriented Programming | Encapsulation of spacecraft state, market inventories, and gameplay behaviour |
| Modular Architecture | Separation of gameplay systems into components with distinct responsibilities |
| Data-Driven Design | External JSON definitions for encounters and gameplay content |
| Weighted Randomization | Controlled procedural encounter and outcome selection |
| State Management | Coordination of resources, spacecraft condition, progression, and gameplay events |
| Defensive Programming | Validation of resource quantities, financial transactions, and cargo capacity |
| Serialization | Persistent expedition state through structured JSON data |
| File Management | Temporary-file save workflow and save format versioning |
| Algorithm Design | Encounter filtering, route calculations, and resource endurance calculations |
| Input Handling | Interactive menus, keyboard input, and autopilot interruption |
| Debugging | Root cause investigation and correction of gameplay and interface defects |
| Software Testing | Incremental functional testing, exploratory playtesting, and regression planning |
| Technical Documentation | Architecture documentation, development history, and engineering case studies |
| Release Engineering | Software packaging, dependency attribution, versioning, and public distribution |

---

## Technology Stack

| Technology | Application |
|---|---|
| C++17 | Core application development |
| C++ Standard Library | Containers, algorithms, randomization, and file operations |
| nlohmann JSON | JSON parsing and application state serialization |
| JSON | External gameplay content and persistent save data |
| ANSI Escape Sequences | Console formatting and visual presentation |
| ASCII Artwork | Environmental and gameplay visualization |
| GCC / G++ | Compilation and executable generation |
| MSYS2 UCRT64 | Windows development environment |
| Visual Studio Code | Development and debugging |
| Git | Version control |
| GitHub | Public technical documentation and software distribution |
| Mermaid | Architectural and system flow diagrams |

The current application is developed without a dedicated
game engine.

SFML is a candidate for future graphical development.

---

## Testing and Quality Assurance

Star Frontier follows an incremental development approach
in which gameplay systems are implemented, tested, refined,
and gradually integrated into the application.

Current testing activities include:

- Manual functional testing.
- Exploratory gameplay testing.
- Resource and transaction boundary testing.
- Save and load validation.
- Defect investigation and root cause analysis.
- Gameplay balancing.
- Windows console compatibility testing.
- Pre-release packaging and validation.

### Recorded Expedition Playtests

| Playtest | Route Progress | Primary Observation |
|---|---:|---|
| Initial Encounter-Enabled Expedition | 280 / 1,000 LY | Integrated procedural encounter evaluation |
| Cargo and Resource Management | 590 / 1,000 LY | Identified a cargo capacity validation defect |
| Advanced Survival Systems | 970 / 1,000 LY | Evaluated fuel depletion and emergency survival |

The second playtest exposed a resource transaction defect,
meaning its progression results cannot be treated as a
reliable gameplay balancing benchmark.

These playtests represent recorded development observations,
not formal statistical performance measurements.

Automated unit testing and integration testing are planned
as the application continues to mature.

For detailed test scenarios, defect investigations, and
planned regression testing, see
[Testing and Validation](docs/TESTING.md).

---

## Development Status

**Status:** Active Development  
**Current Public Release:** v0.3.0-alpha  
**Current Phase:** Console Gameplay and Interactive Navigation

Star Frontier is currently being developed as a playable
console application.

The initial development focus is on establishing a complete,
engaging, and replayable survival experience before
transitioning to a graphical interface.

### Completed Milestones

- [x] Core expedition mechanics
- [x] Spacecraft customization and outfitting
- [x] Resource and cargo management
- [x] Route and checkpoint system
- [x] Autopilot navigation
- [x] Variable propulsion speeds
- [x] Dynamic trading economy
- [x] JSON-driven encounter engine
- [x] Off-route exploration
- [x] Active resource scanning
- [x] Encounter history and cooldowns
- [x] Resource harvesting
- [x] Cargo jettisoning
- [x] Hull damage and repairs
- [x] Emergency survival mechanics
- [x] Distress beacon and rescue mechanics
- [x] Save and load expeditions
- [x] First public playable alpha release

### Current Development Focus

Interactive navigation challenges are being prototyped
to introduce skill-based gameplay alongside the existing
strategic survival simulation.

The initial objective is to transform the Helios Nebula
Crossing into a distinctive expedition milestone.

Current development priorities include:

- Timed keyboard-driven navigation.
- Interactive obstacle avoidance.
- Environment-specific hazards.
- ASCII obstacle presentation.
- Reusable navigation challenge mechanics.
- Asteroid and spacecraft debris field navigation.
- Independent flight simulation and practice.
- Integration with established spacecraft systems.

These features are experimental or planned and should
not be assumed to be available in the current public release.

---

## Future Development

| Development Phase | Status |
|---|---|
| Core Expedition Simulation | Implemented |
| Resource Management and Trading | Implemented |
| Procedural Exploration | Implemented |
| Advanced Survival Systems | Implemented |
| Expedition Persistence | Implemented |
| First Public Alpha Release | Released |
| Interactive Navigation Challenges | In Development |
| Expanded Exploration and Encounters | Ongoing |
| Captain and Crew Management | Planned |
| Captain's Journal | Planned |
| Automated Testing and Architectural Refinement | Planned / Ongoing |
| Console Edition Completion | Planned |
| Graphical Implementation | Long-Term Goal |

The long-term objective is to preserve reusable gameplay
and simulation functionality while transitioning to a
graphical implementation.

Future development may include:

- Captain backgrounds and attributes.
- Specialist crew members.
- Crew-dependent expedition decisions.
- Expedition journals and discovery records.
- Expanded procedural encounter content.
- More complex rescue scenarios.
- Persistent consequences from player decisions.
- Additional expedition configurations.
- Improved gameplay balancing.
- Automated regression testing.
- Graphical presentation using an evaluated framework.

For the complete development plan, milestone completion
criteria, and proposed release schedule, see the
[Development Roadmap](docs/ROADMAP.md).

---

## Development Log

Star Frontier's development log maintains a chronological
record of the project's technical evolution.

Entries document:

- Feature implementation.
- Architectural decisions.
- Gameplay improvements.
- Technical challenges.
- Defect investigations.
- Playtesting observations.
- Development milestones.
- Public software releases.

[Read the Development Log](DEVLOG.md)

---

## Repository Purpose

This section of my software engineering portfolio provides
a technical showcase of Star Frontier's ongoing development,
including its software architecture, engineering decisions,
development history, testing methodology, and future roadmap.

The underlying game source code is maintained in a private
repository to protect the project's intellectual property.

Publicly available materials include:

- Playable development builds.
- Engineering case studies.
- Software architecture documentation.
- System diagrams.
- Testing and validation documentation.
- Development roadmaps.
- Development logs.
- Gameplay screenshots.

Technical walkthroughs, implementation discussions, and
live demonstrations are available upon request.

[Return to Software Engineering Portfolio](../../README.md)

---

## Licensing and Distribution

Star Frontier is proprietary software developed independently
by Adam Cole.

Public development builds are distributed for demonstration
and evaluation purposes under the terms included with each
release.

The public availability of technical documentation and
playable builds does not constitute an open-source release.

### Third-Party Libraries

Star Frontier incorporates JSON for Modern C++ by
Niels Lohmann and contributors, distributed under the
MIT licence.

Applicable third-party copyright and licence notices
are included with public software releases.

---

## About the Developer

**Adam Cole**

Bachelor of Computer Science  
Mount Royal University  
Graduating GPA: 3.93

Star Frontier is an independent software development project
combining my passion for video games, science fiction, and
software engineering.

The project provides an opportunity to apply my computer
science education to the development of a substantial,
evolving software application while continuing to expand
my knowledge of systems programming, software architecture,
simulation design, testing, and software distribution.

### Professional Links

- [GitHub Profile](https://github.com/Adam-Cole)
- [Software Engineering Portfolio](https://github.com/Adam-Cole/software-engineering-portfolio)

---

Copyright (c) 2026 Adam Cole. All rights reserved.

---

*The frontier is vast. Your supplies are limited.
How far will you make it?*