# Star Frontier — Software Architecture

**Developer:** Adam Cole  
**Language:** C++17  
**Current Public Release:** v0.3.0-alpha  
**Last Updated:** December 15, 2026  
**Development Status:** Active Development

---

## 1. Architectural Overview

Star Frontier is an independently developed interstellar
survival and exploration game built around a modular,
object-oriented software architecture.

The application combines deterministic simulation rules
with randomized encounters, persistent application state,
resource management, dynamic trading, and player-driven
decision-making.

The current implementation operates as a console application.
Development prioritizes functional gameplay, maintainability,
and reliable system interactions before transitioning to a
graphical implementation.

### Architectural Objectives

- Maintain clear responsibilities between gameplay systems.
- Encapsulate spacecraft state and resource management.
- Reduce unnecessary duplication of gameplay logic.
- Support data-driven content expansion.
- Preserve expedition state between application sessions.
- Validate operations before modifying application state.
- Develop new gameplay mechanics independently before integration.
- Establish a foundation for future graphical development.

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| C++17 | Core application development |
| C++ Standard Library | Containers, algorithms, randomization, and file operations |
| nlohmann JSON | Data parsing and state serialization |
| JSON | External gameplay content and persistent expedition data |
| ANSI Escape Sequences | Console formatting and visual presentation |
| GCC / G++ | Compilation and executable generation |
| MSYS2 UCRT64 | Windows development environment |
| Visual Studio Code | Development and debugging |
| Git | Version control |
| GitHub | Technical documentation and public software distribution |

The application currently uses a lightweight console-based
implementation without requiring a dedicated game engine.

---

## 3. High-Level System Architecture

The following diagram represents the conceptual relationships
between the application's principal systems.

```mermaid
flowchart TD
    UI[Console Interface]
    CTRL[Expedition Controller]
    SHIP[Spacecraft State]
    ROUTE[Route Management]
    ENC[Encounter Engine]
    TRADE[Trading Stations]
    CARGO[Cargo Management]
    HULL[Hull Maintenance]
    DISTRESS[Emergency Survival]
    SAVE[Save Manager]
    CONTENT[(JSON Gameplay Content)]
    FILE[(Expedition Save File)]

    UI --> CTRL
    CTRL --> SHIP
    CTRL --> ROUTE
    CTRL --> ENC
    CTRL --> TRADE
    CTRL --> CARGO
    CTRL --> HULL
    CTRL --> DISTRESS
    CTRL --> SAVE

    ENC --> CONTENT
    ENC --> SHIP
    TRADE --> SHIP
    CARGO --> SHIP
    HULL --> SHIP
    DISTRESS --> SHIP

    SAVE --> SHIP
    SAVE --> ENC
    SAVE --> TRADE
    SAVE --> FILE
```

The expedition controller coordinates gameplay operations,
while individual systems manage their respective
responsibilities.

Spacecraft state is shared through controlled operations
rather than duplicated independently across gameplay systems.

This diagram describes logical system relationships rather
than an exact source-level dependency graph.

---

## 4. Core System Responsibilities

| Component | Responsibility |
|---|---|
| Application Controller | Main menu, expedition initialization, gameplay coordination, and application lifecycle |
| Ship | Spacecraft state, resources, credits, hull integrity, propulsion, and expedition progress |
| Route | Expedition destinations, checkpoints, and location queries |
| EncounterEngine | Encounter loading, eligibility filtering, weighted selection, and outcome resolution |
| TradingStation | Commodity inventories, market conditions, purchasing, and selling |
| Cargo Management | Cargo collection, capacity management, and jettisoning |
| Ship Maintenance | Hull inspection, damage management, and repair operations |
| Distress Beacon | Emergency survival, rescue attempts, and expedition failure handling |
| SaveManager | Expedition serialization, file management, and state restoration |
| Input Handling | Keyboard input and interactive gameplay controls |
| Ship Name Generator | Data-driven spacecraft name generation |

These components provide distinct areas of responsibility,
allowing gameplay systems to evolve incrementally.

---

## 5. Object-Oriented Design

### Spacecraft State

The spacecraft represents the central stateful entity
within an expedition.

Its responsibilities include:

- Spacecraft identity and class.
- Available financial resources.
- Cargo capacity and resource inventory.
- Hull condition and structural integrity.
- Propulsion configuration.
- Expedition progress and travel history.
- Resource consumption.
- Survival and operational status.

The spacecraft exposes operations through which other
gameplay systems can inspect or modify its state.

Encapsulation helps maintain consistent resource and
spacecraft behaviour across trading, exploration,
navigation, maintenance, and emergency situations.

### State Ownership

The spacecraft is responsible for its own resource and
operational state.

Trading stations maintain their own market inventories.

The encounter engine maintains encounter definitions and
encounter history.

The route system manages location and checkpoint information.

The save manager coordinates the persistence of relevant
state without becoming the primary owner of gameplay logic.

---

## 6. Application Lifecycle

The application supports multiple expedition entry points,
including preconfigured expeditions, custom expeditions,
shortened test expeditions, and previously saved expeditions.

```mermaid
flowchart TD
    START([Application Start])
    MENU[Main Menu]
    CHOICE{Player Selection}
    NEW[Initialize New Expedition]
    LOAD[Restore Saved Expedition]
    LOOP[Expedition Gameplay Loop]
    ACTION[Process Player Action]
    UPDATE[Update Expedition State]
    STATUS{Expedition Status}
    END[Expedition Conclusion]
    EXIT([Application Exit])

    START --> MENU
    MENU --> CHOICE

    CHOICE -->|New Expedition| NEW
    CHOICE -->|Continue Expedition| LOAD
    CHOICE -->|Exit| EXIT

    NEW --> LOOP
    LOAD --> LOOP

    LOOP --> ACTION
    ACTION --> UPDATE
    UPDATE --> STATUS

    STATUS -->|Continue| LOOP
    STATUS -->|Return to Menu| MENU
    STATUS -->|Success or Failure| END

    END --> MENU
```

During an active expedition, the controller coordinates
player actions and evaluates the resulting application state.

This includes travel, exploration, resource transactions,
maintenance, emergency situations, and persistence.

---

## 7. Expedition and Navigation Systems

The expedition simulation distinguishes between progress
toward the destination and the total distance travelled.

This distinction allows exploration and detours to affect
resource consumption without incorrectly advancing the
player toward the final destination.

### Route Management

The route system provides:

- Fixed expedition destinations.
- Intermediate checkpoints.
- Current location identification.
- Upcoming location identification.
- Remaining route distance.
- Checkpoint-aware travel.

### Propulsion

Multiple propulsion configurations allow players to
balance travel speed against fuel consumption and
life-support requirements.

The travel system coordinates:

- Distance advancement.
- Daily resource consumption.
- Checkpoint arrival.
- Spacecraft operational requirements.
- Expedition completion conditions.

### Autopilot

Autopilot reuses established travel functionality rather
than introducing an independent simulation.

Automatic travel can be interrupted by relevant gameplay
conditions, including encounters, checkpoint arrivals,
resource warnings, and player input.

Reusing travel operations helps maintain consistent
simulation behaviour between manual and automated travel.

---

## 8. Resource and Cargo Management

Resource management is a central gameplay system.

The spacecraft maintains an inventory of essential
supplies required for travel, survival, and maintenance.

### Resource Categories

| Resource | Responsibility |
|---|---|
| Fuel | Spacecraft propulsion |
| Oxygen | Life support |
| Food | Life support |
| Water | Life support |
| Spare Parts | Structural maintenance |
| Credits | Economic transactions |

Cargo capacity introduces a physical constraint on
resource acquisition.

Purchasing, harvesting, resource collection, and
jettisoning interact with this constraint.

### State Validation

Resource operations are designed around the following
state invariants:

- Resource quantities should not become negative.
- Cargo usage should remain within available capacity.
- Purchases must remain within available credits.
- Invalid transactions must not modify spacecraft state.
- Travel must respect operational requirements.
- Hull integrity must remain within valid limits.

Validation occurs before applicable state-changing
operations.

This approach reduces the likelihood of inconsistent
application state and unintended gameplay exploits.

---

## 9. Trading and Economic Architecture

Trading stations maintain independent commodity
inventories and market conditions.

Different locations can experience shortages and
surpluses, affecting resource availability and pricing.

The economic system introduces strategic decisions
without requiring a fully simulated external economy.

### Transaction Workflow

```mermaid
flowchart TD
    REQUEST[Player Requests Transaction]
    VALIDATE{Validate Transaction}
    REJECT[Reject Transaction]
    APPLY[Apply Transaction]
    SHIP[Update Spacecraft State]
    MARKET[Update Market Inventory]
    DISPLAY[Display Transaction Result]

    REQUEST --> VALIDATE
    VALIDATE -->|Invalid| REJECT
    VALIDATE -->|Valid| APPLY

    APPLY --> SHIP
    APPLY --> MARKET

    SHIP --> DISPLAY
    MARKET --> DISPLAY
    REJECT --> DISPLAY
```

Transaction validation considers relevant factors such
as available credits, requested quantities, cargo capacity,
and market inventory.

Persistent station inventories allow market conditions
to remain consistent when an expedition is restored.

---

## 10. Data-Driven Encounter Architecture

Star Frontier uses external JSON definitions to represent
procedural encounters and associated gameplay outcomes.

This separates much of the game's content from its
compiled implementation.

### Encounter Categories

- Discoveries
- Hazards
- Opportunities
- Anomalies

### Encounter Definition Responsibilities

Encounter definitions can describe:

- Unique identifiers.
- Narrative presentation.
- Encounter categories.
- Eligibility conditions.
- Selection weights.
- Resource associations.
- Repeatability.
- Cooldown requirements.
- Exploration requirements.
- Potential outcomes and gameplay effects.

### Encounter Processing

```mermaid
flowchart TD
    DATA[(JSON Encounter Definitions)]
    LOAD[Load Encounter Content]
    FILTER[Filter Eligible Encounters]
    SELECT[Weighted Encounter Selection]
    PRESENT[Present Encounter]
    DECISION{Player Decision}
    RESOLVE[Resolve Encounter Outcome]
    EFFECTS[Apply Gameplay Effects]
    HISTORY[Maintain Encounter History]
    CONTINUE[Continue Expedition]

    DATA --> LOAD
    LOAD --> FILTER
    FILTER --> SELECT
    SELECT --> PRESENT
    SELECT --> HISTORY

    PRESENT --> DECISION
    DECISION -->|Investigate or Resolve| RESOLVE
    DECISION -->|Avoid When Permitted| CONTINUE

    RESOLVE --> EFFECTS
    EFFECTS --> CONTINUE
    HISTORY --> CONTINUE
```

Encounter availability can depend on expedition progress,
previous encounters, cooldown requirements, and resource
search criteria.

Weighted random selection introduces variability while
allowing the relative frequency of encounters and outcomes
to be controlled.

### Benefits of Data-Driven Design

- Content can be expanded without recompiling the application.
- Encounter behaviour can be configured consistently.
- Narrative content remains separate from core simulation logic.
- Additional scenarios can reuse existing gameplay effects.
- Balancing adjustments can be made independently of many
  implementation changes.

New categories of gameplay effects may still require
changes to the underlying implementation.

---

## 11. Persistent Application State

Star Frontier supports saving and restoring active expeditions.

The persistence system serializes relevant application state
into a structured JSON document.

### Persisted Information

- Spacecraft identity and configuration.
- Resource inventory and financial state.
- Hull condition.
- Expedition progress.
- Propulsion configuration.
- Encounter history.
- Trading station inventories and market conditions.

### Save Workflow

```mermaid
flowchart TD
    REQUEST[Save Requested]
    CAPTURE[Capture Expedition State]
    SERIALIZE[Serialize State to JSON]
    TEMP[Write Temporary Save File]
    CHECK{Write Successful}
    COMMIT[Rename Temporary File]
    RESULT[Report Save Success]
    ERROR[Report Failure and Attempt Cleanup]

    REQUEST --> CAPTURE
    CAPTURE --> SERIALIZE
    SERIALIZE --> TEMP
    TEMP --> CHECK

    CHECK -->|Yes| COMMIT
    CHECK -->|No| ERROR
    COMMIT -->|Success| RESULT
    COMMIT -->|Failure| ERROR
```

The save manager uses a temporary-file approach to reduce
the risk associated with directly overwriting an existing
save file.

This improves write reliability but does not constitute
a guarantee against every possible filesystem or
unexpected shutdown failure.

### Save Restoration

```mermaid
flowchart TD
    LOAD[Load Requested]
    READ[Read Save File]
    VALIDATE{Validate Save Data}
    RESTORE[Reconstruct Expedition State]
    RESUME[Resume Expedition]
    ERROR[Report Invalid or Unsupported Save]

    LOAD --> READ
    READ --> VALIDATE

    VALIDATE -->|Valid| RESTORE
    VALIDATE -->|Invalid| ERROR

    RESTORE -->|Success| RESUME
    RESTORE -->|Failure| ERROR
```

Save files include version information to identify
supported data formats.

Future development may introduce migration strategies
for compatibility between different save format versions.

---

## 12. Emergency Survival Architecture

The emergency survival system distinguishes between
a spacecraft's ability to travel and its ability to survive.

A spacecraft may become unable to continue travelling
while retaining sufficient life-support resources to
remain operational temporarily.

Emergency gameplay may involve:

- Resource endurance evaluation.
- Structural condition assessment.
- Emergency maintenance.
- Distress beacon deployment.
- Waiting for potential assistance.
- Rescue outcomes.
- Expedition failure reporting.

Separating survival from propulsion allows the application
to represent more meaningful failure states than simply
ending an expedition when fuel is exhausted.

---

## 13. Console Presentation and Input

The current application uses a console interface to
present gameplay information and receive player input.

Presentation features include:

- Context-sensitive menus.
- Colour-coded resource warnings.
- Spacecraft status indicators.
- Hull and cargo capacity visualizations.
- Expedition route displays.
- ASCII artwork.
- Keyboard-driven interaction.

Windows console compatibility is addressed through
terminal initialization and formatting configuration.

The current implementation retains some coupling between
gameplay coordination and console presentation.

Reducing this coupling is an important consideration
before introducing a graphical interface.

---

## 14. Interactive Navigation Architecture

**Status: Experimental / In Development**

Interactive navigation challenges are being developed
to introduce skill-based gameplay alongside the existing
strategic survival simulation.

The initial use case is the Helios Nebula Crossing.

The intended architecture supports additional environments,
including asteroid fields and spacecraft debris fields.

### Design Objectives

- Reusable navigation mechanics.
- Configurable challenge lengths.
- Environment-specific obstacle definitions.
- Persistent spacecraft positioning.
- Timed keyboard input.
- Collision and obstacle resolution.
- Integration with existing resource and hull systems.
- Independent practice and testing.

### Proposed System Relationships

```mermaid
flowchart TD
    SIM[Standalone Flight Simulator]
    EXP[Active Expedition]
    NAV[Navigation Challenge System]
    INPUT[Timed Keyboard Input]
    OBS[(Obstacle Definitions)]
    ART[(Presentation Assets)]
    COLLISION[Obstacle Resolution]
    SHIP[Spacecraft State]

    SIM --> NAV
    EXP --> NAV

    NAV --> INPUT
    NAV --> OBS
    NAV --> ART
    NAV --> COLLISION

    COLLISION --> SHIP
```

The navigation system is initially being developed
independently of the main expedition.

This reduces integration complexity and allows gameplay
mechanics to be evaluated before they become dependencies
of the established simulation.

The diagram represents the intended architecture rather
than a fully completed integration.

---

## 15. Architectural Decisions and Trade-Offs

| Decision | Rationale | Trade-Off |
|---|---|---|
| Console-first development | Prioritize simulation and gameplay functionality | Limited visual presentation |
| Object-oriented spacecraft model | Encapsulate related state and behaviour | Requires careful responsibility management |
| External JSON content | Support flexible content expansion | Requires validation of external data |
| Fixed expedition checkpoints | Provide predictable progression and balancing opportunities | Less geographical freedom |
| Weighted encounter selection | Introduce controlled procedural variability | Requires probability and balancing validation |
| JSON persistence | Provide readable and extensible save data | Requires format version management |
| Temporary-file saving | Reduce direct overwrite risks | Additional filesystem operations |
| Standalone feature prototyping | Reduce integration risks | Requires later integration work |
| Private source repository | Protect proprietary implementation and content | Limits public source-level review |

These decisions reflect the current priorities of an
independently developed application in active development.

---

## 16. Technical Debt and Future Improvements

The following areas have been identified for continued
architectural improvement:

- Further decomposition of the expedition controller.
- Stronger separation of simulation and presentation.
- Centralized validation of external gameplay data.
- More consistent handling of invalid application state.
- Deterministic randomization for repeatable testing.
- Automated unit and integration testing.
- Expanded save format compatibility and migration.
- More robust filesystem failure recovery.
- Reusable navigation challenge configuration.
- Improved cross-platform input abstraction.
- Graphical presentation independent of core gameplay logic.

Technical debt is addressed incrementally as systems mature
and new requirements expose opportunities for improvement.

---

## 17. Future Graphical Architecture

The long-term objective is to transition Star Frontier
from a console application to a graphical game.

The intended transition will preserve reusable simulation
and gameplay functionality wherever practical.

```mermaid
flowchart TD
    CONSOLE[Console Presentation]
    GRAPHICS[Future Graphical Presentation]
    INPUT[Input Abstraction]
    CORE[Core Gameplay Systems]
    DATA[(Gameplay Data)]
    SAVE[(Persistent State)]

    CONSOLE --> INPUT
    GRAPHICS --> INPUT
    INPUT --> CORE

    CORE --> DATA
    CORE --> SAVE
```

This is a target architecture rather than a description
of the current implementation.

SFML is a candidate for evaluation during graphical
development. No final graphical framework decision
has been made.

---

## 18. Related Documentation

- [Project Overview](../README.md)
- [Development Log](../DEVLOG.md)
- [Testing and Validation](TESTING.md)
- [Development Roadmap](ROADMAP.md)
- [Public Playable Release](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.3.0-alpha)

---

## Documentation Scope

This document provides a public-facing overview of
Star Frontier's software architecture.

Implementation details, proprietary gameplay formulas,
unreleased narrative content, and underlying source code
are maintained privately.

Architecture descriptions will evolve alongside the
application.

Copyright (c) 2026 Adam Cole. All rights reserved.