# Star Frontier — Development Log

**Developer:** Adam Cole  
**Language:** C++17  
**Development environment:** Visual Studio Code, MSYS2  
**Current phase:** Persistent playable console prototype  
**Last updated:** December 13, 2026

Navigate to
cd /c/Users/Adam/Documents/star-frontier

Compile
g++ -std=c++17 -Wall -Wextra -g -Iinclude -Ilib src/*.cpp -o star-frontier.exe

Run
./star-frontier.exe

Compile and run
g++ -std=c++17 -Wall -Wextra -g -Iinclude -Ilib src/*.cpp -o star-frontier.exe && ./star-frontier.exe

> Historical dates before the first encounter-enabled playtest are approximate, reconstructed from development discussions.

## Project Overview

Star Frontier is a science fiction survival and exploration game inspired by *The Oregon Trail*. Players captain a spacecraft on a dangerous expedition from civilized space into the largely unexplored frontier, with the ultimate goal of reaching New Eden.

Players manage resources, trade with settlements, investigate discoveries, survive hazards and encounter mysterious phenomena. The initial goal is a fully playable text-based game before introducing graphics using a library such as SFML.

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

## Current Project Status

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

## Development Philosophy

Build the game in incremental, testable stages. Prioritize functional gameplay and maintainable architecture before visual presentation.

Star Frontier should reward preparation, curiosity, adaptability and calculated risk-taking. Each expedition should feel like a unique journey into the unknown, with memorable discoveries, difficult decisions and meaningful consequences.

The frontier should gradually transition from familiar human civilization into increasingly mysterious and alien environments. Encounters should evoke wonder, curiosity, tension, humour and occasionally fear.

Gameplay systems should interact naturally to create emergent stories rather than relying entirely on predetermined narrative sequences.

Player decisions should have meaningful consequences, whether through resource management, exploration, generosity or calculated risk-taking.

The ultimate objective is to establish a polished and enjoyable console-based game before transitioning to graphical development.

## Development Philosophy

Build the game in incremental, testable stages. Prioritize functional gameplay and maintainable architecture before visual presentation.

Star Frontier should reward preparation, curiosity, adaptability and calculated risk-taking. Each expedition should feel like a unique journey into the unknown, with memorable discoveries, difficult decisions and meaningful consequences.
