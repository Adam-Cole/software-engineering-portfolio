# Star Frontier — Development Log

**Developer:** Adam Cole  
**Language:** C++17  
**Graphical framework:** SFML 3.1  
**Development environment:** Visual Studio Code, MSYS2 UCRT64 (Windows)  
**Current phase:** Public graphical alpha (v0.5.0-alpha), active development  
**Last updated:** December 23, 2026


## Build and Run (Windows, MSYS2 UCRT64)

Run from the Star Frontier source repository root. SFML 3.1 is required for the graphical development build; the downloadable release bundles its runtime dependencies.

### Console development build

```bash
g++ -std=c++17 -Wall -Wextra -g -Iinclude -Ilib src/*.cpp -o star-frontier.exe
./star-frontier.exe
```

### Graphical development build

```bash
g++ -std=c++17 -Wall -Wextra -g -Iinclude -Ilib gui/*.cpp \
    $(find src -maxdepth 1 -name '*.cpp' ! -name 'main.cpp') \
    -o star-frontier-preview.exe \
    -lsfml-graphics -lsfml-window -lsfml-audio -lsfml-system
./star-frontier-preview.exe
```

The console and graphical editions have separate entry points. Keep the game's assets and data available from the working directory. In the public release, the graphical executable is named `StarFrontier.exe`.

> Historical dates before the first encounter-enabled playtest are approximate, reconstructed from development discussions.

## Project Overview

Star Frontier is a science fiction survival and exploration game inspired by *The Oregon Trail*. Players captain a spacecraft on a dangerous expedition from civilized space into the largely unexplored frontier, with the ultimate goal of reaching New Eden.

Players manage resources, trade with settlements, investigate discoveries, survive hazards and encounter mysterious phenomena. The original goal was to establish a fully playable text-based game before introducing graphics. That approach led to the integrated SFML graphical alpha released on December 23, 2026.

## November 12, 2026 (approx.) — Project Initialization

- Established the project name and selected C++ as the primary language.
- Configured Visual Studio Code and MSYS2 and established the project structure.
- Implemented the main menu, Ship class and player-defined ship names, with Frontier One as the default.
- Implemented basic expedition travel and fuel, oxygen and food consumption.
- Established a 1,000-light-year expedition and travel speed of 10 light-years per day.
- Chose an object-oriented, console-first approach inspired by The Oregon Trail.

## November 12–15, 2026 (approx.) — Expedition Customization and Economy

- Introduced a starting budget of 10,000 credits and three selectable ship classes.
- Implemented purchasing and returning supplies, cargo restrictions and transaction validation.
- Implemented Quick Start, Custom Expedition and the initial outfitting interface.
- Deferred captain backgrounds and specialist crew until core gameplay is complete.

| Ship | Price (credits) | Hull | Cargo |
|---|---:|---:|---:|
| Scout | 2,000 | 70 | 600 |
| Explorer | 3,500 | 100 | 1,000 |
| Freighter | 5,000 | 140 | 1,600 |

## November 15 – December 5, 2026 (approx.) — Core Survival Mechanics

- Expanded ship status reporting and expedition completion and failure conditions.
- Implemented the final expedition beacon, allowing players to leave final words after an unsuccessful expedition.
- Added distance travelled and remaining distance reporting.
- Implemented a shortened Test Expedition and refined starting supplies.
- Added water as an essential survival resource.

| Resource | Daily consumption |
|---|---:|
| Fuel | 10 |
| Oxygen | 5 |
| Food | 5 |
| Water | 6 |
| **Total** | **26** |

## December 6, 2026 (approx.) — Route and Navigation System

- Introduced the Route class, structured locations and location categories.
- Implemented fixed checkpoints, current and upcoming location detection, terminal route visualization and arrival notifications.
- Separated main route progress from total physical distance travelled.
- Established fixed major locations with randomized encounters between them.

| Location | Distance |
|---|---:|
| Sol Outfitting Station | 0 LY |
| Proxima Outpost | 200 LY |
| Kepler Colony | 400 LY |
| Helios Crossing | 600 LY |
| Horizon Station | 800 LY |
| New Eden | 1,000 LY |

## December 7–8, 2026 (approx.) — Autopilot and Resource Warnings

- Implemented automatic daily travel and spacebar interruption.
- Added automatic checkpoint stops and cross-platform keyboard handling through the Input module.
- Added colour-coded warnings, resource endurance calculations and improved failure reporting.
- Implemented autopilot disengagement and safety lockout when supplies are low, while retaining manual travel.

## December 8–9, 2026 (approx.) — Trading Stations and Dynamic Markets

- Introduced the TradingStation class and docking at eligible locations.
- Created station-specific commodity inventories, purchasing and selling, limited stock and randomized shortages and surpluses.
- Implemented dynamic pricing, buy/sell price differences and persistent inventories within an expedition.
- Integrated market indicators and station trading into navigation.

| Market condition | Price multiplier |
|---|---:|
| Shortage | 2.5× |
| Normal | 1.0× |
| Surplus | 0.6× |

## December 9, 2026 — Exploration and Resource Gathering

- Implemented off-route exploration and resource scanning mechanics.
- Centralized daily resource consumption constants.
- Separated travel, scanning and exploration activities.
- Implemented direct resource gains and losses, cargo-aware recovery and hull damage.
- Added protection against negative resources and hull integrity.

| Activity | Consumes supplies | Advances route |
|---|---|---|
| Travel | Yes | Yes |
| Exploration | Yes | No |
| Resource scanning | Yes | No |
| Station trading | No | No |

## December 9, 2026 — Data-Driven Encounter Architecture

- Integrated the nlohmann JSON library and established a dedicated data directory.
- Designed a reusable encounter schema separating content from gameplay logic.
- Added weighted outcomes, resource effects, hull damage, exploration costs and minimum route progress.
- Established four encounter categories: discoveries, hazards, opportunities and anomalies.

The frontier should feel genuinely unexplored, evoking curiosity, danger, isolation and wonder. Not every encounter needs a tangible reward; some exist purely to enrich the atmosphere.

Notable encounters include The Frozen Crescent, The Sleeping Giant, The Black Beacon, The Seventh Passenger, The Impossible Forest, The Listening World, The Other You and The Man Between Stars.

## December 9, 2026 — Encounter Library Expansion

Expanded the encounter library to 58 unique definitions. Ordinary discoveries and hazards are relatively common, while unusual anomalies are rarer and some encounters only become available deeper into the frontier. New content can be added without recompiling.

| Category | Encounters |
|---|---:|
| Discoveries | 19 |
| Hazards | 15 |
| Opportunities | 14 |
| Anomalies | 10 |
| **Total** | **58** |

## December 9, 2026 — Encounter Engine and History

- Created the EncounterEngine class and JSON loader; successfully loaded all 58 definitions.
- Implemented weighted encounter and outcome selection, minimum progress filtering, resource-specific searches and effect processing.
- Added encounter history, repeatability and distance-based cooldowns shared between passive discoveries and active searches.
- Established that ignored encounters still count as discovered and cooldowns use route progress rather than total distance travelled.

| Category | Repeatable | Unique |
|---|---:|---:|
| Discoveries | 18 | 1 |
| Hazards | 15 | 0 |
| Opportunities | 8 | 6 |
| Anomalies | 0 | 10 |
| **Total** | **41** | **17** |

## December 10, 2026 — Encounter Gameplay Integration

- Implemented the player-facing encounter interface, descriptions and category-specific alerts.
- Added avoidable and unavoidable encounters, investigation choices, cost calculations and supply validation.
- Integrated encounters into manual travel and autopilot interruptions.
- Implemented the active resource scanner interface and connected outcomes to resources and hull integrity.

| Event | Initial probability |
|---|---:|
| Passive encounter per travel day | 25% |
| Active resource detection | 70% |

Availability remains subject to route progress, cooldowns, resource filters and encounter history.

## December 10, 2026 — First Encounter-Enabled Playtest

**Milestone: First playable expedition with integrated random encounters.**

| Metric | Result |
|---|---|
| Destination | New Eden |
| Expedition distance | 1,000 LY |
| Progress achieved | 28% |
| Route distance achieved | Approximately 280 LY |
| Destination reached | No |
| Encounter system | Operational |

### Observations

- The initial survival, navigation, trading and exploration gameplay loop is playable.
- Resource availability and consumption require further playtesting and balancing.
- Natural resource discoveries could provide more meaningful replenishment opportunities.
- The exact cause of expedition failure, ship class and starting supplies were not recorded.

### Proposed improvements

Introduce unlimited harvesting at appropriate natural resource locations. An ice-covered moon should contain effectively unlimited water, allowing successful extraction up to available cargo capacity. Other candidates include water-rich planets, gas giants and oxygen-rich environments. Abandoned spacecraft, supply caches and wreckage should continue to provide finite resources.

Allow players to select collection quantities, preserve extraction risks, introduce cargo jettisoning and test expanded resource gathering before reducing consumption rates.

## December 10, 2026 — Second Expedition Playtest

A second full expedition demonstrated significant improvements in the core survival and exploration gameplay loop.

| Metric | Result |
|---|---|
| Vessel | Event Horizon |
| Destination | New Eden |
| Route progress | 590 / 1,000 LY |
| Progress achieved | 59% |
| Total distance travelled | 650 LY |
| Days survived | 67 |
| Cause of failure | Insufficient fuel |

### Observations

- Exploration and resource gathering provided meaningful opportunities to extend the expedition.
- Identified a purchasing bug that allowed cargo capacity restrictions to be exceeded.
- Identified an input buffer issue that prevented players from entering their final expedition transmission.
- Recognized the need to discard unwanted cargo to accommodate more valuable resources.
- Determined that running out of fuel should not immediately result in expedition failure.

The cargo capacity bug affected the reliability of this playtest as a measure of game difficulty.

## December 10–11, 2026 — Resource Harvesting and Cargo Management

- Introduced unlimited resource harvesting at appropriate natural resource locations.
- Implemented player-controlled collection quantities for finite and unlimited resources.
- Added the CargoManagement module.
- Implemented cargo jettisoning during navigation and resource collection.
- Added confirmation prompts and endurance warnings when discarding essential supplies.
- Improved cargo capacity validation and transaction handling.
- Corrected incomplete encounter descriptions.
- Refined colour-coded encounter headings.
- Implemented randomized ship-name generation with custom naming and rerolling options.
- Corrected final expedition transmission input handling.

These improvements allow players to make more meaningful decisions about resource allocation rather than automatically collecting everything they discover.

## December 11–13, 2026 — Hull Maintenance and Emergency Survival

- Introduced the ShipMaintenance module.
- Implemented hull repairs using spare parts.
- Added maximum hull integrity and percentage-based hull condition reporting.
- Introduced a crippled ship condition that prevents travel until sufficient repairs are completed.
- Separated the ability to travel from the ability to survive.
- Allowed docking at eligible stations despite insufficient travel or life-support supplies.
- Implemented emergency survival mechanics for stranded vessels.
- Introduced distress beacon functionality and rescue opportunities.
- Established rescue probabilities that decrease farther into the frontier.
- Distinguished active distress beacons from final expedition beacons.

Running out of fuel or suffering severe hull damage no longer necessarily marks the end of an expedition. Players may continue surviving aboard their stranded vessel while awaiting assistance, provided sufficient life-support resources remain.

This introduces a new layer of tension and provides opportunities for dramatic recoveries.

## December 11–13, 2026 — Ship Status and Resource Warnings

- Added colour-coded hull integrity and cargo capacity bars.
- Added available cargo space and percentage utilization.
- Introduced earlier yellow resource warnings.
- Improved critical resource warning handling following encounters.
- Added individual resource endurance calculations to ship status.
- Separated travel endurance from survival endurance.
- Integrated hull condition and resource availability into navigation restrictions.

The expanded ship status interface provides players with more actionable information when planning their expeditions.

## December 11–13, 2026 — Third Full Expedition Playtest

**Milestone: First expedition to reach the final stretch of the frontier.**

| Metric | Result |
|---|---|
| Destination | New Eden |
| Expedition distance | 1,000 LY |
| Route progress | 970 LY |
| Progress achieved | 97% |
| Distance remaining | 30 LY |
| Cause of failure | Insufficient fuel |
| Distress beacon system | Successfully tested |

### Observations

- The expedition demonstrated a promising balance between difficulty, tension and enjoyment.
- Emergency survival and distress beacon mechanics created meaningful gameplay after running out of fuel.
- Reaching New Eden appears achievable, although further full-length playtesting is required.
- No immediate reduction in resource consumption or overall difficulty was deemed necessary.

### Future design direction

As expeditions progress deeper into the frontier, resource discoveries and rescue encounters should become increasingly unfamiliar, mysterious and potentially alien.

The transition from civilized space into the unknown should be reflected not only in encounter difficulty but also in the nature of the beings, vessels and environments encountered.

## December 11–13, 2026 — Variable Propulsion System

- Replaced fixed travel speed with selectable propulsion settings.
- Introduced variable daily fuel consumption based on propulsion settings.
- Integrated propulsion settings into navigation and ship status.
- Updated resource warnings, cargo management and endurance calculations to account for variable fuel consumption.
- Implemented checkpoint protection to prevent faster travel speeds from skipping major locations.
- Preserved automatic checkpoint stops during travel.

Players can now make strategic decisions between conserving fuel and reducing the number of days spent consuming life-support resources.

Faster travel is not necessarily more efficient, and slower travel may increase total food, oxygen and water consumption.

Supply rationing was identified as a future extension but deferred until crew mechanics have been designed.

## December 13, 2026 — Encounter Library Expansion

Expanded the JSON-driven encounter library from 58 to 73 encounter definitions.

| Category | Previous | Current |
|---|---:|---:|
| Discoveries | 19 | 29 |
| Hazards | 15 | 15 |
| Opportunities | 14 | 17 |
| Anomalies | 10 | 12 |
| **Total** | **58** | **73** |

New encounters emphasize:

- Alien wildlife and biological sources of food.
- Greater variety in abandoned and derelict spacecraft.
- Unidentified active vessels.
- Unusual biological and technological discoveries.
- Increasingly mysterious encounters deeper into the frontier.

All 73 encounter definitions were successfully loaded by the encounter engine.

Additional concepts were explored, including voluntary assistance to stranded vessels, resource exchanges, recurring captains and a hidden goodwill mechanic that could influence future rescue opportunities.

These more complex encounter mechanics were deferred in favour of implementing expedition persistence.

## December 13, 2026 — Expedition Save and Load Architecture

**Milestone: Persistent expedition state.**

Introduced a dedicated SaveManager module responsible for serializing, storing and restoring expedition data.

### Architectural changes

- Implemented JSON serialization and deserialization for Ship objects.
- Implemented encounter history serialization.
- Implemented trading station inventory and market serialization.
- Introduced a SavedExpedition structure to encapsulate restored expedition state.
- Implemented save file versioning.
- Added saved-state validation and error handling.
- Introduced temporary-file writing to reduce the risk of corrupting existing saves.
- Refactored expedition initialization to support both new and restored expeditions through a shared gameplay loop.

### Persistent expedition data

| Data | Persistence implemented |
|---|---|
| Ship identity and class | Yes |
| Credits | Yes |
| Hull condition | Yes |
| Cargo capacity and supplies | Yes |
| Propulsion setting | Yes |
| Route progress | Yes |
| Total distance travelled | Yes |
| Days travelled | Yes |
| Destination distance | Yes |
| Encounter history and cooldowns | Yes |
| Trading station inventories | Yes |
| Trading station prices | Yes |

Routes are reconstructed from the saved destination distance rather than serialized independently.

Save files are stored separately from static game data in `saves/expedition.json`.

The initial implementation uses a single save slot and restricts saving to the navigation menu to avoid the complexity of restoring partially completed encounters or transactions.

## December 13, 2026 — Save and Load Gameplay Integration

- Activated Continue Expedition on the main menu.
- Added a manual save option to the navigation menu.
- Implemented saving and returning to the main menu.
- Added confirmation before overwriting an unrelated saved expedition.
- Added confirmation before discarding unsaved progress.
- Implemented cancellation of the leave-expedition prompt.
- Added save ownership tracking to protect unrelated saved expeditions.
- Implemented save cleanup following completed or failed expeditions.
- Added visual differentiation when no saved expedition is available.

### First persistence playtest

Successfully saved an active Test Expedition at Proxima Outpost, returned to the main menu and restored the expedition.

| Metric | Restored state |
|---|---|
| Route progress | 80 / 400 LY |
| Total distance travelled | 100 LY |
| Days travelled | 12 |
| Propulsion setting | High Thrust |
| Fuel | 511 |
| Oxygen | 125 |
| Food | 201 |
| Water | 138 |
| Spare parts | 25 |
| Cargo utilization | 1,000 / 1,000 |

The expedition loaded correctly.

The same playtest also demonstrated successful cargo jettisoning during resource collection and checkpoint protection while travelling at higher speeds.

Further testing is required to independently verify persistent market inventories, encounter cooldowns, save overwriting, corrupted-save handling and save cleanup following expedition completion or failure.

## December 13, 2026 — Interface Refinements and Windows Compatibility

- Refined leave-expedition menu wording to clearly distinguish quitting from resuming gameplay.
- Added a greyed-out Continue Expedition option when no save exists.
- Identified unnecessary ship-naming prompts in Test Expedition and proposed automatic test vessel naming.
- Identified passive travel encounters triggering immediately upon checkpoint arrival.
- Began refining encounter generation to prevent passive encounters at named checkpoints while preserving deliberate resource searches.
- Created a comprehensive `.gitignore` to exclude compiled executables, build artifacts, temporary files and player saves.
- Added Windows-specific console initialization to enable ANSI colour processing when launching the executable directly.
- Successfully tested launching Star Frontier by double-clicking the Windows executable.

### Development milestone

Star Frontier can now be launched directly as a Windows executable, played across multiple sessions and resumed from a saved expedition without requiring the development terminal.

The project has progressed from an initial survival simulation into a persistent, playable console-based game with interconnected navigation, exploration, trading, survival and resource management systems.

## December 14, 2026 — Interactive Navigation Challenges

**Milestone: Introduction of interactive, skill-based gameplay.**

Development began on a reusable navigation challenge system designed to introduce interactive gameplay beyond the existing menu-driven exploration and resource management mechanics.

The initial motivation was to transform the Helios Nebula Crossing into a memorable expedition milestone inspired by the river-crossing sequences of classic expedition games.

### Design Objectives

- Introduce skill-based gameplay alongside strategic resource management.
- Create a reusable navigation system rather than a location-specific implementation.
- Provide meaningful consequences for navigation mistakes.
- Introduce environmental hazards that distinguish different regions of the frontier.
- Establish gameplay mechanics that can eventually transition into a graphical implementation.
- Maintain compatibility with existing ship, resource and damage systems.

## December 14, 2026 — Navigation Challenge Architecture

Designed a reusable, data-driven navigation challenge architecture capable of supporting multiple hazardous environments.

### Planned Challenge Types

| Challenge | Characteristics |
|---|---|
| Small Asteroid Field | Short navigation challenge |
| Medium Asteroid Field | Moderate navigation challenge |
| Large Asteroid Field | Extended navigation challenge |
| Debris Field | Navigation through spacecraft wreckage |
| Helios Nebula Crossing | Specialized environmental and biological hazards |

Rather than developing separate implementations for each environment, the navigation system is intended to support configurable challenge lengths, obstacle pools, difficulty levels and environmental characteristics.

This approach reduces code duplication and allows additional navigation challenges to be introduced without substantially modifying the underlying gameplay engine.

### Data-Driven Design

- Created initial JSON navigation challenge definitions.
- Designed reusable obstacle definitions.
- Developed 34 obstacle scenarios across 17 hazard types.
- Established environment-specific obstacle pools.
- Separated obstacle presentation from navigation behaviour.
- Prepared external ASCII artwork assets for future integration.

Asteroid fields will primarily feature asteroids and spacecraft debris, while nebula environments will introduce more unusual astronomical phenomena and unfamiliar lifeforms.

This distinction helps establish a unique identity for each hazardous environment.

## December 14, 2026 — ASCII Artwork and Console Presentation

Developed an initial collection of ASCII artwork for navigation obstacles.

### Environmental Hazards

- Asteroids
- Spacecraft debris
- Plasma storms
- Gravitational anomalies
- Protostellar jets
- Radiation pockets
- Electromagnetic disturbances
- Subspace distortions
- Unidentified biological organisms

Larger and more detailed artwork was developed for several prominent nebula hazards, including plasma storms, gravitational anomalies and enormous alien lifeforms.

The use of ASCII artwork allows visual gameplay concepts to be explored within the existing console application without introducing a graphical framework prematurely.

Separating artwork from gameplay logic will also support the eventual replacement of console graphics with graphical assets.

## December 14, 2026 — Standalone Manual Navigation Prototype

Implemented an initial standalone manual navigation prototype to evaluate the core gameplay mechanics independently of the main expedition.

### Implemented Prototype Features

- Three-lane navigation system.
- Persistent vessel positioning between obstacles.
- Randomized obstacle generation.
- Six initial hazard types.
- ASCII obstacle and spacecraft rendering.
- Progressive obstacle difficulty.
- Player-controlled navigation manoeuvres.
- Fuel consumption during navigation.
- Hull damage resulting from collisions.
- Detection of crippled and destroyed vessels.
- Successful, interrupted and cancelled crossing states.
- Independent testing through a temporary main menu integration.

The prototype reuses existing ship functionality for resource consumption, hull damage and vessel condition validation.

This avoids duplicating established gameplay logic and ensures that navigation challenges remain consistent with the broader survival simulation.

### Architectural Considerations

The initial prototype was deliberately isolated from the main expedition loop.

This allows the navigation mechanics to be developed and tested without introducing unnecessary dependencies or risking regressions in established systems such as trading, expedition persistence and emergency survival.

## December 14, 2026 — Initial Navigation Playtest

Completed an initial playtest of the turn-based manual navigation prototype.

### Observations

- Three-lane navigation provides a functional foundation for obstacle avoidance.
- Persistent vessel positioning introduces spatial constraints.
- Existing hull and resource systems can support meaningful collision consequences.
- ASCII artwork provides a recognizable visual representation of approaching hazards.
- Untimed navigation lacks the urgency expected from a hazardous crossing.
- Menu-based input feels too similar to the existing encounter system.

### Design Decision

Following the initial playtest, the navigation system was reconsidered in favour of timed, keyboard-driven gameplay.

Rather than allowing unlimited time to evaluate each obstacle, players should have a limited response window in which to identify hazards and perform an appropriate manoeuvre.

This represents a shift from purely turn-based decision-making toward a hybrid system combining strategic resource management with real-time player interaction.

## December 14, 2026 — Timed Navigation and Keyboard Input

Designed the next iteration of the manual navigation prototype around non-blocking keyboard input and timed obstacle resolution.

### Proposed Controls

| Input | Action |
|---|---|
| Left Arrow | Move one lane to port |
| Right Arrow | Move one lane to starboard |
| Up Arrow | Maintain current course immediately |
| No Input | Maintain current course when the response window expires |

### Technical Approach

- Non-blocking keyboard input.
- Monotonic clock-based timing.
- Time-limited navigation decisions.
- Progressive reduction in response windows.
- Dynamically updated countdown indicators.
- Colour-coded urgency indicators.
- Automatic course maintenance when no input is received.
- Console screen clearing and cursor repositioning.
- Immediate feedback following obstacle resolution.

The timed implementation is intended to remove the need for Enter-key confirmation and provide a more responsive gameplay experience.

Initial response windows range from ten seconds during earlier stages to five seconds during later stages.

These values remain subject to playtesting and balancing.

### Future Navigation Improvements

- Animated ASCII obstacles.
- Visually approaching hazards.
- Continuous vessel movement.
- Multiple simultaneous obstacles.
- Moving environmental hazards.
- Sequential obstacle planning.
- Sensor interference.
- Unpredictable biological behaviour.
- Collision detection during continuous navigation.

The long-term objective is to create an interactive crossing that feels distinct from the game's standard encounter system while remaining compatible with the existing console architecture.

## December 14, 2026 — Flight Simulator Concept

Proposed a dedicated Flight Simulator mode that allows navigation challenges to be practised independently of an active expedition.

### Development Benefits

- Immediate access to navigation challenges.
- Reduced testing time.
- Repeatable gameplay testing.
- Easier difficulty balancing.
- Independent validation of obstacle behaviour.
- Reduced risk of introducing regressions into the main expedition.

### Player Benefits

- Practise navigation without risking an active expedition.
- Become familiar with navigation controls.
- Experience different hazardous environments.
- Improve obstacle avoidance skills before attempting major crossings.

The simulator is intended to reuse the same navigation challenge engine as the main game while operating on a temporary vessel.

Simulator activity will not modify active expedition progress or saved expedition state.

This provides both a useful development tool and an additional player-facing feature without requiring a separate gameplay implementation.

## December 14, 2026 — Engineering Decisions and Lessons Learned

### Reusability Over Specialized Implementations

The Helios Nebula Crossing is being developed as part of a generalized navigation challenge system rather than as an isolated minigame.

This allows the same underlying architecture to support future asteroid fields, debris fields and other hazardous environments.

### Prototype Before Integration

The navigation mechanics are being developed and evaluated independently before being integrated into the main expedition.

This reduces development dependencies and allows gameplay problems to be identified before introducing additional complexity.

### Iterative Gameplay Development

Initial playtesting demonstrated that a technically functional implementation does not necessarily provide the intended gameplay experience.

The transition from untimed navigation to timed keyboard interaction reflects an iterative development process in which design decisions are evaluated through practical testing.

### Separation of Presentation and Gameplay

Navigation behaviour, obstacle definitions and visual presentation are intended to remain separate.

This will support future graphical development without requiring the underlying navigation mechanics to be completely rewritten.

### Preservation of Existing Systems

Navigation challenges will reuse established ship, resource management and hull damage functionality wherever possible.

Integration with expedition persistence, emergency survival and distress beacon mechanics will occur after the standalone navigation system has matured.

## December 14, 2026 — Development Status

### Completed

- [x] Initial Helios Nebula Crossing design
- [x] Reusable navigation challenge architecture design
- [x] Initial JSON navigation challenge definitions
- [x] Environment-specific obstacle design
- [x] Initial ASCII artwork collection
- [x] Expanded ASCII artwork for major nebula hazards
- [x] Standalone manual navigation prototype
- [x] Three-lane vessel positioning
- [x] Randomized obstacle generation
- [x] Hull damage and fuel consumption integration
- [x] Initial independent navigation playtest

### In Development

- [ ] Timed arrow-key navigation
- [ ] Dynamic countdown presentation
- [ ] Progressive response-time difficulty
- [ ] External obstacle and artwork integration
- [ ] Improved obstacle generation and navigation fairness

### Planned

- [ ] Dedicated Flight Simulator mode
- [ ] Small, medium and large asteroid field challenges
- [ ] Debris field challenges
- [ ] Mandatory Helios Nebula Crossing
- [ ] Animated ASCII obstacles
- [ ] Moving environmental hazards
- [ ] Sequential obstacle navigation
- [ ] Life-support consumption during crossings
- [ ] Emergency survival and distress beacon integration
- [ ] Navigation challenge persistence
- [ ] Save and load compatibility
- [ ] Navigation difficulty balancing
- [ ] Graphical navigation implementation

### Development Summary

December 14 marked the beginning of Star Frontier's transition from a predominantly strategic survival simulation toward a hybrid experience combining resource management, procedural exploration and interactive skill-based gameplay.

The navigation challenge system represents an important architectural milestone, establishing a foundation for reusable interactive gameplay across multiple environments.

Development will continue through independent prototyping, iterative playtesting and gradual integration with the established expedition systems.

## December 15, 2026 — Pre-Release Testing and Console Formatting

During preparation of the first public alpha release,
a console formatting defect was discovered when launching
the application without existing save data.

### Issue

The disabled Continue Expedition option applied grey
terminal formatting without restoring the default colour.

This caused subsequent menu options, input prompts and
menu redraws to inherit the disabled formatting.

### Root Cause

A missing ANSI formatting reset in the conditional
rendering of the main menu.

### Resolution

- Restored default terminal formatting immediately
  after displaying the disabled menu option.
- Added defensive formatting initialization at the
  beginning of the main menu rendering function.

### Engineering Lesson

Conditional interface rendering must restore shared
presentation state to prevent unintended side effects
in subsequent application output.

## Historical Project Status — December 15, 2026

> This is a snapshot of the console milestone as recorded on December 15; later entries supersede its pending items.

As of December 15, 2026, Star Frontier is a playable, persistent console-based survival and exploration game featuring 73 data-driven encounters and a complete expedition gameplay loop.

The furthest recorded full-length expedition reached 970 of the required 1,000 light-years to New Eden.

### Development Milestones

| Milestone | Status |
|---|---|
| Playable console prototype | Complete |
| Core survival mechanics | Complete |
| Dynamic trading economy | Operational |
| Data-driven encounter engine | Operational |
| Encounter library | 73 encounters |
| Emergency survival and rescue | Operational |
| Variable propulsion | Operational |
| Expedition persistence | Operational |
| Direct Windows executable launching | Successfully tested |
| Successful full-length expedition | Pending |
| Graphical interface | Planned |

### Full-Length Expedition Playtest History

| Playtest | Route progress | Completion |
|---|---:|---:|
| First | 280 LY | 28% |
| Second | 590 LY | 59% |
| Third | 970 LY | 97% |

> The second playtest was affected by a cargo capacity bug and is not a reliable measure of overall game difficulty.

### Implemented Systems

- Main menu, Quick Start, Custom Expedition and Test Expedition
- Ship customization and randomized ship-name generation
- Three ship classes and starting expedition economy
- Resource purchasing, selling and cargo capacity restrictions
- Fixed route checkpoints and navigation
- Variable propulsion settings and fuel consumption
- Autopilot and automatic checkpoint stops
- Colour-coded resource and hull warnings
- Dynamic trading station markets
- Off-route exploration and active resource scanning
- Finite and unlimited resource harvesting
- Player-controlled resource collection
- Cargo jettisoning
- JSON-driven encounter architecture
- 73 encounter definitions
- Weighted encounters and outcomes
- Unique encounters and encounter cooldowns
- Hull damage and repairs using spare parts
- Crippled vessel mechanics
- Emergency survival and distress beacons
- Rescue opportunities
- Final expedition transmissions
- Detailed ship status and endurance reporting
- Expedition saving and loading
- Persistent encounter history and trading station serialization
- Save versioning and basic validation
- Windows console compatibility

### Upcoming Development Milestones

#### Phase 1 — Survival and Resource Management

- [x] Unlimited resource harvesting
- [x] Player-controlled resource collection quantities
- [x] Cargo jettisoning
- [x] Hull repairs using spare parts
- [x] Emergency survival mechanics
- [x] Distress beacons and rescue opportunities
- [x] Variable travel speed
- [ ] Supply rationing
- [ ] Resource and economy balancing
- [ ] Successful full-length expedition to New Eden

#### Phase 2 — Expedition Depth

- [x] Expanded encounter library (73 encounters)
- [ ] Captain's journal
- [ ] Progressive encounter weighting
- [ ] Increasingly alien encounters deeper into the frontier
- [ ] Expanded distress beacon encounters
- [ ] Additional wildlife and biological discoveries
- [ ] Additional trading opportunities
- [ ] More complex encounter decisions
- [ ] Assistance to stranded vessels
- [ ] Frontier goodwill mechanic
- [ ] Recurring vessels and captains
- [ ] Station-specific encounters
- [ ] Improved expedition statistics
- [ ] Additional frontier locations

#### Phase 3 — Persistence and Replayability

- [x] Save and load expeditions
- [x] Persistent encounter history serialization
- [x] Persistent station inventory serialization
- [x] Random ship-name generation
- [x] Save versioning
- [x] Save overwrite protection
- [x] Save and quit functionality
- [ ] Complete persistence regression testing
- [ ] Multiple save slots (optional)
- [ ] Captain backgrounds
- [ ] Crew mechanics and specialist crew members
- [ ] Additional ship classes
- [ ] Expedition difficulty settings

#### Phase 4 — Distribution and Graphical Development

- [x] Direct Windows executable launching
- [x] Windows ANSI colour compatibility
- [x] Git repository exclusions for generated files and player saves
- [ ] Package a standalone playable release
- [ ] Evaluate SFML for graphical implementation
- [ ] Develop a graphical navigation interface
- [ ] Introduce visual ship status and cargo management
- [ ] Create graphical encounter presentations
- [ ] Transition completed console gameplay systems into a graphical game

## December 15, 2026 — First Public Console Alpha

Published v0.3.0-alpha as a playable Windows console development preview in the public software-engineering portfolio repository. The game source remained private; the showcase provided the downloadable build and technical documentation.

[Star Frontier v0.3.0-alpha](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.3.0-alpha)

The later v0.4.0-alpha console milestone introduced interactive navigation challenges and expanded expedition persistence, as recorded in the subsequent development entries and release changelog.

---

## December 14–17, 2026 — Interactive Navigation and Expedition Completion

Building on the console survival and encounter systems, the focus shifted toward making hazardous regions of space feel like interactive challenges rather than purely numerical consequences.

- Developed the Helios Nebula Crossing as a timed directional navigation minigame.
- Introduced a standalone Flight Simulator for practising crossings independently of a live expedition.
- Integrated Helios as a required crossing at the 600 LY checkpoint on the standard route (240 LY on the shortened test route).
- Added rare asteroid fields, with choices to bypass them using additional fuel, accept hull damage, or manually navigate through them.
- Updated travel and autopilot to stop at unresolved navigation hazards and prevent players from skipping mandatory crossings.
- Persisted resolved navigation events across save/load operations.
- Added navigation rule and save/load regression tests.

### Playtesting milestone

The game was successfully completed for the first time, reaching New Eden with approximately two days of fuel remaining. This was an important validation of the survival loop: the expedition was challenging without being impossible, and the navigation minigame contributed to the experience rather than disrupting it.

The test also prompted a revision of the save system: finishing an expedition should not delete a checkpoint that the player might wish to replay.

## December 18, 2026 — Named Save Slots and Expedition History

- Replaced the single-save workflow with five named save slots.
- Added descriptive save labels, vessel names, progress, and explicit overwrite/delete confirmation.
- Retained earlier checkpoints after victory or defeat so players could revisit different decisions.
- Implemented Expedition History, recording the five most recent completed voyages, including victories, failures, distance, duration and causes of loss.
- Separated saved checkpoints from completed expedition records.
- Implemented the Captain's Log to preserve significant events, decisions, station visits, encounters, rescues, navigation challenges and their consequences.
- Integrated journal entries with save/load and completed histories.
- Expanded automated tests and documented repeatable regression and gameplay test cases.

### Design decision

A save represents a moment in a journey, not ownership of a single outcome. An earlier checkpoint can be replayed without deleting or altering previously recorded outcomes.

The Captain's Log gives each journey a narrative identity. When a voyage ends, its decisions and final transmission can be revisited as the story of a past traveller.

## December 19, 2026 — Transition to Graphical Development

**Milestone: Star Frontier moved from a playable console prototype to a functioning 2D graphical prototype using SFML 3.1.**

Created a separate graphical-prototype branch to protect the existing console implementation while transitioning the game incrementally.

### Graphical presentation and architecture

- Established the SFML development environment using MSYS2 UCRT64 and C++17.
- Created an industrial science-fiction dashboard, featuring a top-level propulsion readout, resource endurance meters, hull integrity, cargo capacity, credits and route progress.
- Introduced an angled Explorer vessel sprite against an animated space background, with a separate overhead representation for navigation.
- Implemented the ExpeditionController to coordinate actual daily travel, checkpoint arrivals and pending activities rather than simulating movement only in the interface.
- Reused the existing Ship, Route, Encounter and trading systems instead of rewriting gameplay rules for the GUI.

### Gameplay integration

- Added graphical daily travel and interruptible autopilot with safety lockouts.
- Implemented encounter dialogs with investigation, outcomes, resource recovery, quantity adjustment and cargo jettisoning.
- Added trading station dialogs with live stock, prices, on-board quantities, shortages, surpluses and validated buy/sell transactions.
- Implemented graphical resource searching, including successful detections, unsuccessful searches and insufficient-supply handling.
- Introduced standalone cargo management and hull maintenance.
- Differentiated in-space maintenance from docked repairs: field maintenance advances time and consumes life support in addition to spare parts; docked maintenance consumes only spare parts.
- Added selectable partial repairs at stations.
- Implemented the graphical distress beacon and rescue workflow for stranded or crippled vessels.

### User experience and defensive programming

- Added yellow, temporary low-supply notifications and persistent red critical-supply warnings, with transparent shading.
- Removed redundant warning copy and improved visual feedback for autopilot lockouts.
- Refined shortage/surplus row shading and reset resource recovery quantity when moving to the next supply.
- Confirmed that docking locks travel/search actions until undocking; replenishing supplies restores eligibility when the vessel leaves the station.
- Expanded unit and interaction tests alongside each vertical feature.

## December 20, 2026 — Real-Time Navigation, Visual Effects and Audio

- Integrated a continuous top-down navigation minigame into the graphical Helios crossing and rare asteroid fields.
- Replaced discrete directional movement with smooth horizontal steering, acceleration, deceleration and fighter-style banking represented using 2D art.
- Replaced simple obstacle shapes with textured asteroid, debris and anomaly artwork.
- Added animated lightning arcs, flexing nebula leviathan tendrils, visual hazard cues and distinct movement patterns for different obstacle types.
- Introduced diagonal and lateral asteroid sweeps, drifting debris, oscillating plasma, curved gravitational anomalies, angled jets, rifts and harmless sensor phantoms.
- Implemented a fixed-step flight simulation with trajectory guidance, collision checks, pausing, focus-loss handling and consistent resource consequences.
- Kept independent training scenarios available without affecting real expedition progress.

### Sound design

- Added navigation, collision, engine, hazard and crossing-completion sound effects.
- Added feedback for propulsion, supply warnings, encounters, resource discoveries, docking and station arrival.
- Refined engine, impact and docking audio to convey greater weight.
- Differentiated low-reserve and critical-reserve warning cues to communicate urgency.
- Improved fuel-depletion feedback and fanfares for successful crossings and reaching New Eden.
- Added a sound toggle and context-sensitive playback to reduce unnecessary repetition.

### Engineering notes

The graphical minigame uses reusable, testable simulation rules separately from graphical presentation. Visual obstacle animation, trajectory cues and collision coordinates are synchronized with the same flight state. This makes the experience more fluid while preserving the strategic resource consequences established in the console version.

## December 20, 2026 — Graphical Expedition Lifecycle and Persistence

- Implemented the graphical final failure report, displaying actual loss causes, contributing factors, final telemetry and optional typed final transmission.
- Added a graphical main menu, Quick Start, Custom Expedition, Test Expedition, Instructions and Flight Simulator.
- Implemented vessel registration with custom or generated names, and graphical outfitting using real cargo and credit accounting.
- Made the Explorer available for graphical gameplay; Scout and Freighter remain visible but locked until their own artwork is ready.
- Integrated named save-slot dialogs with the existing SaveManager, including save names, progress metadata, overwrite confirmation and deletion.
- Preserved checkpoints on victory or defeat; restored saved state without automatically resuming autopilot.
- Introduced graphical Expedition History with detailed reports, scrollable Captain's Logs and final transmissions.
- Added the ability to review the live journal without advancing the expedition clock.
- Kept deterministic development fixtures isolated from real save and history records.

### Design decision

The GUI is an alternative presentation layer over shared expedition state, not a separate game. Retaining the existing persistence and gameplay models improves maintainability, keeps console data useful, and makes individual gameplay rules testable without opening a graphics window.

## December 20, 2026 — Echoes of the Lost and Persistent Universe

**Milestone: failed expeditions now have consequences that can outlive the original playthrough.**

The initial concept of a final beacon has developed into a connected-world storytelling mechanic. When an expedition fails, a future captain may encounter that vessel near its last recorded location and decode its actual final transmission.

- Introduced rare, location-sensitive encounters with previously lost expeditions, using real historical vessel names, telemetry, loss causes and final messages.
- Added salvage opportunities based on the resources actually remaining at the time of failure.
- Separated the permanent wreck archive from the recent-five Expedition History and individual named save slots.
- Stored the original loss report independently of mutable salvage quantities.
- Persisted cargo depletion immediately, preserving uncollected supplies for future expeditions even after restarting the game.
- Kept wrecks, final transmissions and historical reports discoverable after their cargo is exhausted.
- Prevented earlier checkpoint loads from replenishing the global salvage stock.
- Imported eligible failed expeditions still present in the prior history format without regenerating depleted inventories.
- Recorded recovered quantities in the current Captain's Log.
- Added regression coverage for persistence, partial and complete depletion, cargo capacity, failed writes, history rotation, unique outcome identity and legacy migration.

### Design rationale

A failed expedition is no longer simply a game-over screen. The wreck becomes part of the frontier, and a previous player's difficult journey can provide both a story and a practical opportunity for a later expedition.

The world archive and the save slot have deliberately different lifecycles. A checkpoint can be replayed, but shared-world salvage cannot be rolled back by loading that checkpoint. This creates persistent consequences without sacrificing the freedom to replay a journey.

### Testing status

The latest persistence-focused regression tests passed in the development testing environment, with graphical dialog interaction checks performed using an SFML API shim. Native graphical rendering, audio and a full end-to-end salvage playthrough on Windows remain to be validated. Earlier graphical milestones were iteratively compiled and playtested during development.

---

## December 21, 2026 — Fleet Expansion, Distinct Vessel Gameplay and Flight Simulator

Today Star Frontier progressed from a single graphical expedition vessel to a three-class fleet. The Scout, Explorer and Freighter now offer distinct strategic and real-time flight experiences; the Explorer continues to represent the original balanced experience.

### Fleet artwork and graphical integration

- Enabled the Scout and Freighter in graphical Quick Start, Custom Expedition and Flight Simulator, with the Explorer remaining the default.
- Added original class-specific transparent travel and top-down navigation artwork, with distinct silhouettes, engine exhaust locations and matching collision geometry.
- Integrated class-aware artwork into registration, the expedition dashboard, navigation briefings, flight and arrival at New Eden, including expeditions loaded from earlier compatible checkpoints.
- Preserved the existing Explorer art and retained the existing save format and original title-screen presentation.

### Distinct gameplay characteristics

| Characteristic | Scout | Explorer | Freighter |
| --- | ---: | ---: | ---: |
| Maximum hull | 70 | 100 | 140 |
| Cargo capacity | 600 | 1,000 | 1,600 |
| Custom purchase (CR) | 2,000 | 3,500 | 5,000 |
| Standard travel (LY/day) | 12 | 10 | 8 |
| Standard fuel (units/day) | 7 | 10 | 12 |
| Quick Start endurance (standard days) | 25 | 35 | 40 |

- Implemented class-specific distance and consumption across all four propulsion modes: Economical, Standard, High Thrust and Emergency Burn.
- Differentiated lateral speed, acceleration, braking, banking and leveling in the fixed-step flight simulation, allowing the Scout to feel agile and the Freighter to feel heavy.
- Updated preparation, recommended reserves, scanning and investigation costs, endurance estimates and autopilot safety checks to use actual vessel characteristics.
- Retained the original life-support consumption rates, fixed navigation hazard costs and Explorer propulsion and handling profile.

### Flight Simulator redesign

- Replaced the expedition-style practice flow with direct ship and course selection, a ready prompt, live training and results.
- Retained both Helios and asteroid-field courses, with the selected class carried back to course selection after each result.
- Isolated practice state from expedition travel, checkpoints, history, final transmissions and persistent wrecks. The real expedition still presents strategic choices for hazardous regions.

### Informed vessel selection

- Added side-by-side comparisons of all propulsion modes, standard fuel efficiency, relative handling characteristics, starting costs or stocked reserves, hull and cargo.
- Displayed the estimated first leg to Proxima, preparation budgets and recommended reserves for the selected vessel.
- Derived comparison values from the actual gameplay model and outfitting logic rather than maintaining a second set of hard-coded statistics.

### Heavy Freighter visual refinement

- Redesigned the Freighter as a broad industrial transport with three substantial ochre cargo banks, reinforced side modules and six visible cyan engines.
- Increased its travel-view footprint and registration scale so its mass and cargo purpose are apparent next to the Explorer and Scout.
- Matched the broader top-down artwork to a 128 × 123.2 logical-pixel neutral collision footprint and adjusted its vertical position to accommodate banking. Rendering, exhaust, collisions and proximity feedback use consistent geometry.
- Retained Scout and Explorer artwork and all previously established class propulsion, handling, hull and cargo values. The wider Freighter collision footprint is an intentional navigation trade-off.

### Design rationale

Vessel selection should change the player's strategy, not merely change the artwork. The Scout rewards efficiency, nimble navigation and frequent resupply; the Explorer offers a familiar middle ground; and the Freighter trades speed, fuel economy and maneuverability for large reserves and greater maximum hull. These profiles are an initial balance pass, not a guarantee of equal completion rates.

A standalone training session teaches the controls without requiring campaign decisions or altering any permanent progress. Keeping comparisons tied to the underlying model prevents misleading registration information as balance changes.

### Testing and playtesting

- All 29 root-level headless C++ regression test programs passed following the final Freighter update. Added coverage for fleet artwork geometry, class-specific navigation and travel, simulator isolation, comparison accuracy, and the heavier Freighter's visual bounds. Existing persistence, rescue, warning and encounter tests remained green.
- Verified the replacement PNGs retain transparency and the original Explorer artwork remains unchanged. The incremental source patch passed its application check.
- The console build compiled during the class-gameplay update. Native SFML rendering and audio were not available in the headless environment.
- Iterative Windows playtesting by the developer confirmed the fleet expansion, gameplay differentiation, direct simulator, comparison screen and revised Freighter were working well. The final visual refinement was approved.
- Full-length expeditions with each class, all six ship/course practice combinations, long-term resource balance and comprehensive native regression remain valuable next checks.

---

## December 22, 2026 — Asteroid Combat, Cinematic Presentation and Release Polish

Today's work focused on making the graphical expedition feel like a cohesive game rather than a collection of working systems. The changes addressed usability, tactical variety, ship identity, audiovisual storytelling and regression coverage.

### Safer cargo and trading interactions

- Preserved the selected resource and its visible highlight in jettison dialogs, including when recovering cargo from encounters, distress assistance and persistent wrecks.
- Distinguished buying (green) from selling (amber) using explicit transaction labels, cost/proceeds and confirmation controls.
- Added a separate sale-review step showing quantity, unit price, total proceeds and remaining onboard stock. Cancellation returns to the same selection without changing the ship or station.
- Retained market shortage/surplus indicators, with new trading visits defaulting to Buy. Applied the same clarity to initial Sol outfitting and returns.

The change responds to an actual playtest issue: accidentally selling supplies when intending to purchase them. Irreversible actions now require a more deliberate interaction.

### Asteroid gunner mode and vessel identity

- Added a second active way to navigate asteroid fields: a mouse-aimed gunner mode with approaching rocks that grow as they close on the ship. The player can click or hold fire, destroy incoming hazards, or suffer collisions.
- Added staggered asteroid salvos, different durability, visible hit feedback, rocky explosions, a firing cooldown indicator and class-specific weapon effects.
- Reused the fixed-step flight session rather than implementing a separate expedition system. Both pilot and gunner use one fuel unit per wave, with no separate fuel cost per shot, and neither advances expedition time.
- Gave each vessel its own weapon profile: Scout rapid light pulse (1 damage, 0.12 s reload), Explorer dual pulse (2 damage, 0.22 s), Freighter heavy plasma (4 damage, 0.50 s). The wider, slower Freighter's stronger shots offer an alternative to difficult evasive flying.
- Made passive passage more costly: the bypass now requires 12 fuel and direct passage inflicts 18 hull damage. Direct passage requires confirmation when it could be fatal.
- Introduced short, medium and long fields (6, 9 and 11 waves). Conditional distribution is 50%, 35% and 15%; the rare campaign field occurrence remains unchanged at 10% per expedition. Length is stored in navigation state, preventing a reload or aborted crossing from rolling a more favorable field.
- Expanded the standalone simulator to Helios, asteroid pilot and asteroid gunner courses, with fixed or random asteroid lengths, a readiness prompt and isolated practice. Both asteroid modes use the same field-length rules as the campaign.

### Cinematic arrival and studio identity

- Added a full-screen New Eden arrival presentation showing a frontier colony on a largely unexplored planet, with actual expedition statistics, the victory fanfare and access to the completed Captain's Log.
- Added a teaser for Outpost, the proposed sequel, and the line "Coming soon from Puzzle Box Games."
- Created a mechanical Puzzle Box Games startup mark using original layered artwork, animated shifting box faces and letters settling into place. The approximately 4.35-second sequence is skippable and is followed by the main-menu artwork and menu fade-in.
- Added the studio name to the main menu and a Credits page. Instructions, Credits and Exit share the bottom row.

### Audio direction and iterative polish

- Synchronized brief mechanical slide, detent, lock and wordmark cues to the startup animation; replaced abrasive initial sounds with softer, satisfying clicks.
- Added consistent sci-fi interface-button feedback. Following comparison and playtesting, retained the selected console-sweep sound (option A).
- Improved combat sound with alternate laser blasts, layered rocky fragmentation, directional feedback and a heavier asteroid-to-hull crash. Impacts take priority over quieter shot tails.
- Added original AI-assisted looping music across the game's major contexts: Beyond the Horizon (main menu), Between the Stars (travel), Helios Crossing, Against the Odds (both asteroid modes) and Final Transmission (terminal loss and beacon).
- Introduced a background-music state policy with scene transitions, pause/resume, travel position restoration, context-sensitive volume and mute behavior. Action music yields to result fanfares; the final-transmission cue is subdued while the actual message is being transmitted. The victory presentation retains its fanfare rather than adding competing background music.

### Design decisions and verification

The goal is to make the tactical choice meaningful rather than simply adding a shooting sequence. A longer field is a different risk calculation; each vessel's weapon cadence and evasive abilities encourage a different approach. The core simulation remains shared, training remains independent, and checkpoint persistence continues to preserve the player's ability to retry.

All 38 root-level headless regression programs passed in the development environment, including the previous suite and new tests for gunner behavior, asteroid length/persistence, cinematic timing, studio sound timing, menu layout and music-routing policy. Earlier dialog interaction checks used an SFML API shim. The developer reported successful iterative playtests, including the final sound and asteroid-length update. Native Windows audiovisual and full-route balance verification remain separate release checks.

At the end of December 22, the graphical build was still unreleased. The next priorities were a final Windows regression pass, representative complete expeditions with each vessel, and packaging a clean graphical distribution. Encounter illustrations remain a potential future enhancement, not a completed feature.

---

## December 23, 2026 — v0.5.0-alpha: Graphical Debut

**Release milestone:** Published Star Frontier's first graphical alpha for Windows x64 on GitHub as a pre-release. The release is the culmination of the console-first development strategy: build, test and refine the simulation before introducing a graphical presentation layer and real-time gameplay.

[Star Frontier v0.5.0-alpha — Graphical Debut](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.5.0-alpha)

### Release preparation and dependency management

- Completed a Windows graphical development build and prepared a portable evaluation folder containing `StarFrontier.exe`, `assets/`, `data/`, player documentation and runtime DLLs.
- Inspected the executable's imports using `objdump -p` and followed the dependencies of the imported DLLs recursively. Distinguished Windows-provided libraries from redistributable third-party libraries.
- Identified 24 non-Windows runtime DLLs for inclusion in the release. The package is intended to run without requiring the player to install MSYS2, GCC or SFML separately.
- Prepared release-specific player instructions, the changelog, game licence, third-party notices and packaged library licence files.
- Collected the corresponding MSYS2 runtime package information and third-party source materials. During the collection process, a missing `cmp` utility initially prevented binary comparisons; the release inventory then underwent further review.
- Prepared a companion third-party-source archive containing the collected source materials for the bundled open-source components. Runtime and source inventory checks covered 24 DLLs and 17 official source archives. This verification is not a comprehensive legal or reproducible-build audit.
- Kept the game's proprietary source, test executables and personal save data out of the intended public playable package. Published the game and companion sources separately so players do not need to download development source materials to play.
- Updated the release description and removed the internal publisher-only note without replacing the release assets.

### Release artifacts

| Artifact | Purpose |
| --- | --- |
| `Star-Frontier-v0.5.0-alpha.zip` | Portable Windows x64 graphical evaluation build |
| `Star-Frontier-v0.5.0-alpha-third-party-sources.zip` | Companion source collection for bundled third-party libraries |
| GitHub release notes | Version, platform, installation instructions and feature summary |
| `PLAYING.md` and `CHANGELOG.md` | Player instructions and release history |
| `LICENSE.txt`, `THIRD_PARTY_NOTICES.md`, `licenses/` | Game terms, attribution and bundled third-party notices |

### Verification status

The developer reported that the standalone release package launched and played successfully on the Windows development machine and that the published release workflow was complete. The graphical alpha was published as a pre-release. All 38 root-level headless regression programs had passed in the December 22 development environment; these tests and iterative manual Windows playtesting provided distinct forms of evidence.

This does not establish compatibility with every Windows installation. A second clean Windows environment without the development toolchain, comprehensive native audiovisual regression and representative full-route testing across the three classes remain recommended. The release is an alpha, not a finished commercial product.

### Portfolio and technical showcase

- Updated the root software-engineering portfolio README with the v0.5.0-alpha badge, graphical download link, SFML technology stack, current gameplay and engineering highlights.
- Prepared the complete updated Star Frontier showcase README, with a graphical screenshot gallery, installation instructions, technical documentation links and the original console development archive.
- Published the expedition dashboard screenshot and resolved a broken Markdown image reference. The file existed as `expedition.JPG`, while the link used `expedition.jpg`; the capitalization mismatch mattered on GitHub even though Windows treated the names as equivalent.
- Expanded the planned gallery to include the main menu, vessel selection, trading station, Helios Crossing, asteroid gunner mode and a Freighter sustaining damage during manual asteroid navigation. The latter illustrates both vessel-specific handling and impact feedback.
- Identified a screenshot-capture usability issue: opening an interactive snipping overlay causes the flight simulator to pause because it loses keyboard focus. Recommended non-interrupting capture shortcuts or selecting a frame from recorded gameplay rather than changing the flight safety behavior.

The root portfolio screenshot fix was confirmed by the developer. The project gallery was prepared and additional screenshots were being captured and added; not every gallery image was independently verified on GitHub.

### Engineering lessons

- A successful development build is not sufficient evidence of a portable release. The complete dependency chain, clean launch environment, packaged resources and documentation must be considered together.
- Clearly distinguish the game executable and player assets from redistribution notices and corresponding third-party source materials.
- Repository paths and filename capitalization must match the deployed files exactly. A case-insensitive local filesystem can hide a defect that is exposed by the publishing environment.
- The focus-loss pause protects players from avoidable damage when switching windows; screenshot workflows should accommodate that behavior.

### Proposed follow-up — Display settings and screenshot capture

Reviewed the existing SFML window creation and fixed 1280 × 720 logical layout. A fixed-resolution fullscreen launch was proposed as an immediate option, provided the monitor supports that video mode. A robust display-settings implementation should preserve aspect ratio, map physical mouse coordinates into the logical UI view and support windowed, fullscreen and borderless modes. Future features could include an F11 toggle, persistent settings and a built-in screenshot hotkey.

These are follow-up proposals; no fullscreen rebuild or new released executable has been confirmed.

### Proposed follow-up — macOS and Linux portability

Reviewed the available source for Windows dependencies. The core C++17 simulation, JSON data model and SFML-based rendering and audio are largely portable. The console's platform-specific input code already distinguishes Windows and POSIX terminals. The current published package, however, is Windows x64 only.

Proposed development work:

- Introduce a cross-platform CMake build for the graphical and console targets, explicitly excluding the console entry point from the graphical executable.
- Build against compatible SFML 3.1 libraries on macOS and Linux.
- Separate read-only bundled assets from writable save, history and persistent-universe data. For macOS, resolve resources from the application bundle and store player data in an appropriate writable user directory.
- Package a macOS application bundle with the required runtime libraries; evaluate Intel and Apple Silicon architecture coverage, code signing and notarization.
- Consider GitHub Actions in the private source repository to automate build and regression checks across platforms, with release binaries distributed separately through the public portfolio.
- Verify native graphics, audio, input, display scaling and persistence on target operating systems before announcing support.

No native macOS or Linux graphical build has been compiled, playtested or released. Cross-platform support remains a proposed engineering milestone.

---

## Current Project Status — December 23, 2026

**Phase:** Public graphical alpha v0.5.0-alpha; ongoing development  
**Supported release platform:** Windows x64  
**Technology:** C++17, SFML 3.1, nlohmann/json, Git, Visual Studio Code, MSYS2 UCRT64

Star Frontier has progressed from a text-only survival simulation into a publicly downloadable 2D graphical game. The core rules remain shared between the original console project and graphical application. The graphical edition combines strategic survival and exploration, real-time navigation and combat, three distinct vessel classes, persistent consequences from failed expeditions, cinematic presentation and contextual audio.

| Milestone | Status |
| --- | --- |
| Playable console prototype | Completed; console alpha builds available |
| Successful full-length console expedition | Completed; New Eden reached |
| Full graphical expedition workflow and interactive navigation | Implemented; iteratively playtested |
| Named saves, Captain's Log and Expedition History | Implemented |
| Persistent wrecks and finite salvage | Implemented; extended end-to-end regression ongoing |
| Three playable vessel classes and independent Flight Simulator | Implemented |
| Asteroid piloting and gunnery, variable field lengths | Implemented |
| Cinematic arrival and animated studio introduction | Implemented |
| Contextual soundtrack and sound effects | Implemented |
| Headless regression suite | 38 programs passed December 22 |
| Windows x64 graphical distribution | Published December 23 |
| Updated portfolio showcase | Root updated; expanded project gallery prepared and being populated |
| Advanced fullscreen/display settings | Proposed; not confirmed in release |
| macOS and Linux distributions | Proposed; not compiled or tested |

### Next development milestones

- [ ] Verify the downloaded release on a second clean Windows 10/11 x64 PC without MSYS2 or development libraries on PATH.
- [ ] Conduct comprehensive native regression for graphical menus, audio transitions, docking, rescue, named saves, final beacons and permanent wreck salvage.
- [ ] Complete all ship/course/length training combinations and repeated full-route expeditions with Scout, Explorer and Freighter.
- [ ] Refine resource economy, navigation difficulty, vessel balance and encounter variety using repeatable playtest observations.
- [ ] Complete the screenshot gallery and maintain public documentation in step with future releases.
- [ ] Introduce resolution-independent display scaling, fullscreen/windowed settings and optional built-in capture.
- [ ] Introduce CMake and automated cross-platform builds; validate macOS and Linux before publishing supported builds.
- [ ] Expand encounter illustrations and frontier content.
- [ ] Explore captain backgrounds, specialist crew and supply rationing.

## Development Philosophy

Build the game in incremental, testable stages. Prioritize functional gameplay and maintainable architecture before visual presentation; use a shared rules model and preserve established behavior as new interfaces and persistent systems are added.

Star Frontier should reward preparation, curiosity, adaptability and calculated risk-taking. Each expedition should feel like a unique journey into the unknown, with memorable discoveries, difficult decisions and meaningful consequences.

The frontier should gradually transition from familiar human civilization into increasingly mysterious and alien environments. Encounters should evoke wonder, curiosity, tension, humour and occasionally fear.

Gameplay systems should interact naturally to create emergent stories rather than relying entirely on predetermined narrative sequences.

Player decisions should have meaningful consequences, whether through resource management, exploration, generosity or calculated risk-taking. Past expeditions can become a lasting part of the frontier through persistent wrecks and final transmissions.

With the console foundation and first graphical release established, the next objective is to improve balance, deepen the experience, verify release quality and broaden accessibility through careful platform and display support.
