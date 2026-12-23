# Star Frontier

### An Interstellar Survival and Exploration Game

**Independent Software Engineering Project | C++17 · SFML · JSON | Active Development**

![Language](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus)
![Graphics](https://img.shields.io/badge/Graphics-SFML_3-8CC445)
![Platform](https://img.shields.io/badge/Platform-Windows_x64-blue)
![Status](https://img.shields.io/badge/Status-Active_Development-orange)
![Release](https://img.shields.io/badge/Release-v0.5.0--alpha-green)
![License](https://img.shields.io/badge/License-Proprietary-lightgrey)

*The comforts of civilized space are behind you. The unknown lies ahead.*

Star Frontier is an original science-fiction survival and exploration game inspired by the resource management, decision-making and emergent storytelling of classic expedition games. As captain of an interstellar spacecraft, you must travel 1,000 light-years toward the distant colony of New Eden, balancing dwindling supplies, uncertain discoveries and dangerous regions of space.

The project began as a console application to establish and validate the underlying gameplay systems before introducing graphics. It has since evolved into an integrated 2D graphical game using SFML, with shared simulation logic, interactive navigation, three distinct playable spacecraft, persistent expedition state and a universe shaped by previous failures.

## Project Status

**Last updated:** December 23, 2026

| Milestone | Status |
| --- | --- |
| Console expedition prototype | Playable; full expedition to New Eden completed in playtesting |
| Graphical gameplay integration | Implemented; iterative Windows playtesting |
| Real-time flight navigation and audio | Implemented |
| Named saves, history and Captain's Log | Implemented |
| Persistent wrecks and salvage | Implemented; extended cross-playthrough verification ongoing |
| Three playable vessel classes | Implemented; positive iterative playtests; balance refinement ongoing |
| Standalone flight simulator and vessel comparison | Implemented |
| Asteroid combat and variable-length hazards | Implemented; difficulty balancing ongoing |
| Cinematic arrival, studio identity and contextual soundtrack | Implemented; positive iterative playtests |
| Graphical public release | v0.5.0-alpha released December 23, 2026 |

## Playable Development Build

**Version:** v0.5.0-alpha  
**Platform:** Windows x64 (Windows 10/11)  
**Release date:** December 23, 2026  
**Release type:** Public graphical alpha

[![Download Star Frontier](https://img.shields.io/badge/Download-Graphical_Alpha-2EA44F?style=for-the-badge&logo=github)](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.5.0-alpha)

1. Download `Star-Frontier-v0.5.0-alpha.zip` from the release assets.
2. Extract the entire ZIP to a folder of your choice.
3. Run `StarFrontier.exe` from that folder.
4. See `PLAYING.md` for controls and gameplay instructions.

Keep the `assets` and `data` folders, runtime DLLs and documentation in their original locations alongside the executable. No separate SFML or compiler installation is intended to be required. The separately published third-party source archive is not the playable build.

This is an early alpha; balancing, content, compatibility and presentation remain under development. Keep backups of important saves and report reproducible defects.

**Earlier console demo:** [Download v0.3.0-alpha](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.3.0-alpha).

## Gameplay Screenshots

### Graphical Edition — v0.5.0-alpha

#### Expedition dashboard

![Graphical expedition dashboard](screenshots/graphical/expedition.JPG)

*Manage supplies, monitor hull integrity and travel toward New Eden using manual navigation or autopilot.*

#### Main menu

![Star Frontier main menu](screenshots/graphical/main-menu.JPG)

*Start or continue an expedition, access the Flight Simulator and review past journeys.*

#### Vessel selection

![Vessel selection and gameplay characteristics](screenshots/graphical/vessel-selection.JPG)

*Compare the Scout, Explorer and Freighter before committing to a playstyle.*

#### Trading station

![Graphical trading station](screenshots/graphical/trading-station.JPG)

*Buy and sell resources at frontier stations, where commodity inventories and prices vary.*

#### Helios Nebula crossing

![Helios real-time navigation challenge](screenshots/graphical/helios-crossing.JPG)

*Navigate animated hazards with class-specific ship handling.*

#### Asteroid field — manual navigation

![Freighter sustaining an asteroid impact](screenshots/graphical/asteroid-navigation.JPG)

*The Freighter navigating a hazardous asteroid field, demonstrating collision effects, hull damage and vessel-specific handling.*

#### Asteroid gunner mode

![Asteroid gunner mode](screenshots/graphical/asteroid-gunner.JPG)

*Defend the vessel against approaching asteroids using class-specific weapons.*

### Console Development Archive

These earlier screenshots document the project's original console implementation and the development of the underlying simulation:

- [Console main menu](screenshots/main-menu.png)
- [Checkpoint arrival](screenshots/checkpoint-arrival.png)
- [The Forgotten Garden](screenshots/forgotten-garden.png)
- [The Glass Rain](screenshots/glass-rain.png)
- [Expedition playtest](screenshots/expedition-playtest.png)
- [First finished expedition](screenshots/First%20Finished%20Expedition.JPG)


## Gameplay Features

- **Expedition preparation:** Choose, register and outfit a Scout, Explorer or Freighter, balance starting credits and allocate limited cargo capacity.
- **Survival and resource management:** Manage fuel, oxygen, food, water, spare parts and hull integrity.
- **Expedition navigation:** Travel manually or use interruptible autopilot, with multiple propulsion settings and safety lockouts.
- **Dynamic trading economy:** Trade at frontier stations with changing stocks, prices, shortages and surpluses.
- **Exploration:** Search for resources, investigate procedural encounters and recover supplies within available cargo capacity.
- **Hull maintenance and rescue:** Repair your vessel, dock for more efficient maintenance or deploy a distress beacon when stranded.
- **Interactive navigation:** Pilot through the Helios Nebula or rare short, medium and long asteroid fields, or confront the asteroids in real-time gunner mode with class-specific weapons.
- **Flight training:** Practise Helios, asteroid piloting and asteroid gunnery with any vessel, independently of expedition progress.
- **Cinematic storytelling:** Animated Puzzle Box Games introduction, a frontier arrival at New Eden, and a five-track soundtrack that responds to the journey.
- **Persistent journeys:** Maintain named checkpoints, review expedition histories and read the Captain's Log.
- **A persistent frontier:** Discover the wrecks of previous failed expeditions, recover what remains of their cargo and read their original final transmissions.

## Latest Milestone — Tactical Navigation and Cinematic Polish

Asteroid fields now offer two interactive approaches: pilot the ship through the field or shoot approaching rocks in gunner mode. A safe bypass consumes 12 fuel, while direct passage costs 18 hull. Active crossings cost one fuel per wave. Short, medium and long fields contain 6, 9 and 11 waves respectively; the selected length persists with the expedition.

| Weapon | Scout | Explorer | Freighter |
| --- | --- | --- | --- |
| Profile | Light pulse | Dual pulse | Heavy plasma |
| Damage per hit | 1 | 2 | 4 |
| Reload (seconds) | 0.12 | 0.22 | 0.50 |

The standalone simulator now supports both asteroid approaches and the different field lengths. Trading and cargo controls were refined to prevent unintended sales and preserve selection.

A mechanical animated studio introduction, cinematic New Eden arrival, accessible Credits page and five original AI-assisted music loops give the graphical game a consistent identity. The arrival also introduces Outpost, a proposed sequel set on New Eden. The soundtrack responds to travel, hazards and failure rather than playing an uninterrupted generic loop.

## Previous Milestone — Three Distinct Expedition Vessels

Each vessel presents a different approach to the journey to New Eden. Selection now explains actual gameplay characteristics before the player commits to a ship.

| | Scout | Explorer | Freighter |
| --- | --- | --- | --- |
| Playstyle | Agile and efficient | Balanced | Heavy and durable |
| Hull capacity | 70 | 100 | 140 |
| Cargo capacity | 600 | 1,000 | 1,600 |
| Standard travel (LY/day) | 12 | 10 | 8 |
| Standard fuel (units/day) | 7 | 10 | 12 |

All three have distinct travel and navigation artwork, class-dependent propulsion and handling, and tailored outfitting recommendations. The Freighter's reinforced industrial silhouette and six engines communicate its larger cargo capacity and slower maneuverability. The Explorer preserves the original flight and travel profile.

The Flight Simulator is now an independent training experience: choose a vessel, course and applicable field length, confirm readiness and fly. It uses the same fixed-step navigation model as the expedition without creating or modifying player checkpoints, expedition reports or persistent wrecks.

## Previous Milestone — Echoes of the Lost

When a captain's expedition fails, the game preserves its last known location, condition, final resources and optional final transmission. Later expeditions may discover that vessel and recover any remaining salvage.

The wreck's inventory is shared across subsequent journeys. A recovered supply cannot be collected again from the same wreck merely by loading an earlier checkpoint, but the wreck and its message remain part of the local frontier even after everything has been salvaged.

This mechanic connects resource management, procedural exploration and emergent storytelling through persistent application state. A failed expedition can become a meaningful encounter in a future playthrough.

## Technical Overview

Star Frontier uses C++17 and a modular architecture developed through incremental feature implementation. Core simulation logic handles spacecraft state, route progression, encounter selection, transaction validation and persistence. SFML supplies the graphical presentation, input handling and audio; the graphical application reuses the established gameplay systems rather than duplicating them.

Encounter descriptions, weighted outcomes, eligibility and effects are represented through external JSON data. Presentation-independent controllers and session models make gameplay rules testable without launching a graphical window.

### Technologies and engineering practices

| Area | Implementation |
| --- | --- |
| Language | C++17, standard library, object-oriented programming |
| Graphics and sound | SFML 3.1, 2D sprites, animated HUD, layered cinematics, streamed music and effects |
| Data | nlohmann/json, external encounter definitions and persistent JSON |
| Architecture | Shared gameplay models, controllers, interaction sessions, separate presentation |
| Simulation | Procedural weighted encounters, fixed-step real-time flight |
| Persistence | Named checkpoints, bounded outcome history, permanent wreck inventory |
| Quality assurance | Assertion-based regression tests, deterministic fixtures and manual playtesting |
| Development | Git, feature branch workflow, VS Code, MSYS2 UCRT64 (Windows) |

## Engineering Highlights

- **Separation of concerns:** Migrated console mechanics incrementally into a GUI while preserving shared domain logic and storage.
- **Defensive state management:** Validated transactions, cargo limits, hazard resolution and safety restrictions before changing expedition state.
- **Persistence semantics:** Distinguished replayable checkpoints, recent terminal outcomes and a durable cross-expedition universe.
- **Failure-aware writing:** Used temporary-file replacement, stable outcome identity, retry handling and fail-closed salvage operations to protect persisted data.
- **Model-driven selection:** Built vessel comparisons from the gameplay profiles and outfitting calculations so the interface reflects the rules actually used by the simulation.
- **Isolated training:** Reused navigation mechanics in a disposable flight simulator session instead of invoking campaign progression.
- **Data-driven navigation:** Shared pilot/gunner costs, class weapon profiles and stable saved field lengths.
- **Context-aware audio:** Separated music routing and effect policies from rendering, with testable scene transitions.
- **Regression-focused verification:** 38 headless regression programs passed on December 22; added targeted regression coverage and isolated graphical scenarios as systems evolved.

## Development Roadmap

- [x] Core survival, route, economy and encounter systems
- [x] Console navigation minigame, named saves, history and journal
- [x] SFML graphical dashboard and expedition workflows
- [x] Real-time navigation and audiovisual feedback
- [x] Graphical expedition lifecycle and persistence
- [x] Persistent universe and finite salvage
- [ ] Full graphical regression and balance verification
- [x] Graphical Scout and Freighter support and dedicated vessel artwork
- [x] Unique propulsion/handling profiles, class-aware selection, and direct flight practice
- [x] Dual asteroid navigation modes, distinct weapons and variable-length fields
- [x] New Eden cinematic, animated studio splash, credits and contextual soundtrack
- [ ] Full-route balance testing across all three vessel classes
- [ ] Broader exploration content, captain backgrounds, crew and rationing
- [x] Windows graphical alpha packaging and public release (v0.5.0-alpha)
- [ ] Continued clean-machine compatibility, native audiovisual regression and player-feedback verification

## Technical Documentation

| Document | Description |
| --- | --- |
| [Engineering Case Study (PDF)](docs/Star_Frontier_Engineering_Case_Study.pdf) | Professional overview of the project's engineering accomplishments |
| [Software Architecture](docs/ARCHITECTURE.md) | System design and component responsibilities |
| [Testing and Validation](docs/TESTING.md) | Playtesting, defect investigation and regression testing |
| [Development Roadmap](docs/ROADMAP.md) | Milestones and future development objectives |
| [Development Log](DEVLOG.md) | Chronological milestones, design decisions and playtesting |

The public documents include material from earlier development phases; the release notes and graphical showcase describe the newly published build. Player instructions and the release changelog are included in the downloadable game.

## Repository Purpose

This repository is a public technical showcase of Star Frontier's software design, development progress and engineering decisions. The underlying game source code remains in a private repository to protect the project's intellectual property.

Technical walkthroughs, implementation discussions and live demonstrations are available upon request.

## Licensing and Distribution

Star Frontier is proprietary software developed independently by Adam Cole under Puzzle Box Games. Public alpha builds are provided under the evaluation terms included in each release. The source code of the game remains private.

The build incorporates SFML, nlohmann/json and supporting runtime libraries. See the included `LICENSE`, `THIRD_PARTY_NOTICES.md` and `licenses/` directory for applicable terms. The release page also provides a separate companion archive of third-party library sources.

## Developer

**Adam Cole**  
Bachelor of Computer Science, Mount Royal University

Star Frontier combines my interest in video games, science fiction and software engineering through a practical, continually evolving independent project.

*The frontier is vast. Your supplies are limited. How far will you make it?*

[Return to Software Engineering Portfolio](../../README.md)

Copyright (c) 2026 Adam Cole. All rights reserved.
