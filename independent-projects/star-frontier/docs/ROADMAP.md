# Star Frontier — Development Roadmap

**Developer:** Adam Cole  
**Current Public Release:** v0.3.0-alpha  
**Last Updated:** December 15, 2026  
**Development Status:** Active Development

---

## 1. Project Vision

Star Frontier is an original interstellar survival and
exploration game inspired by the resource management,
decision-making, and emergent storytelling of classic
expedition games.

The long-term objective is to create a complete,
replayable science-fiction survival experience that
rewards preparation, curiosity, adaptability, and
calculated risk-taking.

Each expedition should present unique discoveries,
meaningful decisions, unexpected challenges, and
memorable consequences.

From a software engineering perspective, the project
provides an opportunity to develop a substantial
application through incremental architecture,
implementation, testing, documentation, and distribution.

---

## 2. Development Strategy

Star Frontier follows a console-first development strategy.

Core gameplay systems are implemented and evaluated
before introducing the additional complexity associated
with graphical development.

### Development Principles

- Prioritize functional gameplay before visual presentation.
- Develop systems incrementally.
- Reuse established functionality wherever practical.
- Separate configurable content from implementation.
- Validate application state before modifying it.
- Prototype experimental features independently.
- Evaluate design decisions through practical playtesting.
- Document significant technical decisions.
- Publish playable builds at meaningful milestones.
- Address technical debt as application complexity increases.

---

## 3. Development Status Overview

| Phase | Development Focus | Status |
|---|---|---|
| 1 | Core Expedition Simulation | Implemented |
| 2 | Resource Management and Trading | Implemented |
| 3 | Procedural Exploration | Implemented |
| 4 | Advanced Survival Systems | Implemented |
| 5 | Expedition Persistence | Implemented |
| 6 | First Public Alpha Release | Released |
| 7 | Interactive Navigation | In Development |
| 8 | Expanded Expedition Gameplay | Planned |
| 9 | Software Quality and Refinement | Ongoing |
| 10 | Console Edition Completion | Planned |
| 11 | Graphical Implementation | Planned |

Implemented phases remain subject to refinement,
testing, balancing, and architectural improvements.

---

## 4. Phase 1 — Core Expedition Simulation

**Status: Implemented**

Establish the fundamental expedition gameplay loop.

### Completed Features

- [x] Main application menu.
- [x] Quick Start mode.
- [x] Custom Expedition mode.
- [x] Shortened Test Expedition mode.
- [x] Multiple spacecraft classes.
- [x] Spacecraft customization.
- [x] Random spacecraft name generation.
- [x] Expedition destinations.
- [x] Fixed route checkpoints.
- [x] Daily travel simulation.
- [x] Expedition progress tracking.
- [x] Manual travel.
- [x] Automated travel.
- [x] Spacecraft status reporting.
- [x] Expedition success and failure handling.

### Engineering Outcome

Established the core object-oriented spacecraft model
and expedition controller upon which subsequent
gameplay systems are built.

---

## 5. Phase 2 — Resource Management and Trading

**Status: Implemented**

Introduce strategic preparation, resource consumption,
inventory management, and economic decision-making.

### Completed Features

- [x] Fuel management.
- [x] Oxygen management.
- [x] Food management.
- [x] Water management.
- [x] Spare parts management.
- [x] Financial resource management.
- [x] Cargo capacity restrictions.
- [x] Initial spacecraft outfitting.
- [x] Resource purchasing.
- [x] Resource selling.
- [x] Dynamic trading station inventories.
- [x] Commodity shortages and surpluses.
- [x] Location-dependent market pricing.
- [x] Resource transaction validation.
- [x] Cargo jettisoning.
- [x] Resource endurance calculations.
- [x] Variable propulsion configurations.

### Continuing Improvements

- [ ] Refine resource consumption.
- [ ] Evaluate starting supply configurations.
- [ ] Refine trading prices and availability.
- [ ] Improve economic balancing.
- [ ] Evaluate additional resource types where appropriate.

### Engineering Outcome

Established interacting resource and economic systems
with controlled state modification and transaction
validation.

---

## 6. Phase 3 — Procedural Exploration

**Status: Implemented / Content Expansion Ongoing**

Introduce variability and emergent storytelling through
data-driven encounters.

### Completed Features

- [x] External JSON encounter definitions.
- [x] Weighted encounter selection.
- [x] Weighted outcome selection.
- [x] Encounter categories.
- [x] Unique encounters.
- [x] Repeatable encounters.
- [x] Encounter cooldowns.
- [x] Progress-dependent encounter availability.
- [x] Avoidable and unavoidable encounters.
- [x] Active resource scanning.
- [x] Off-route exploration.
- [x] Resource recovery.
- [x] Natural resource harvesting.
- [x] Encounter-based hull damage.
- [x] Encounter history tracking.

### Planned Content Expansion

- [ ] Additional planetary discoveries.
- [ ] Expanded derelict spacecraft encounters.
- [ ] Additional unidentified vessels.
- [ ] Unfamiliar biological organisms.
- [ ] Additional stranded traveller scenarios.
- [ ] More unusual astronomical phenomena.
- [ ] Expanded late-expedition encounters.
- [ ] More complex encounter decisions.
- [ ] Long-term consequences from selected encounters.

### Engineering Outcome

Established a data-driven content architecture that
supports expansion without requiring every encounter
to be individually implemented in compiled code.

---

## 7. Phase 4 — Advanced Survival Systems

**Status: Implemented**

Expand survival gameplay beyond basic resource
consumption and expedition failure.

### Completed Features

- [x] Hull integrity management.
- [x] Spacecraft damage.
- [x] Hull repairs.
- [x] Spare parts consumption.
- [x] Critical hull condition warnings.
- [x] Crippled spacecraft conditions.
- [x] Resource shortage warnings.
- [x] Critical resource warnings.
- [x] Autopilot safety interruptions.
- [x] Separation of travel and survival conditions.
- [x] Emergency survival options.
- [x] Distress beacon deployment.
- [x] Rescue mechanics.
- [x] Final expedition transmissions.

### Continuing Improvements

- [ ] Expanded rescue scenarios.
- [ ] More varied emergency situations.
- [ ] Additional consequences of structural damage.
- [ ] Improved emergency resource management.
- [ ] Additional late-expedition rescue possibilities.
- [ ] Expanded expedition failure reporting.

### Engineering Outcome

Introduced more expressive operational and failure
states, allowing gameplay to continue under certain
conditions even when normal spacecraft travel is
no longer possible.

---

## 8. Phase 5 — Expedition Persistence

**Status: Implemented**

Allow players to preserve and restore active expeditions.

### Completed Features

- [x] JSON-based expedition serialization.
- [x] Save file creation.
- [x] Save file loading.
- [x] Spacecraft state persistence.
- [x] Resource inventory persistence.
- [x] Expedition progress persistence.
- [x] Propulsion configuration persistence.
- [x] Encounter history persistence.
- [x] Trading station state persistence.
- [x] Save format version information.
- [x] Temporary-file save workflow.
- [x] Continue Expedition functionality.
- [x] Disabled Continue option when no save exists.
- [x] Save and return to main menu functionality.
- [x] Manual save and load validation.

### Future Improvements

- [ ] Expanded malformed-save testing.
- [ ] Improved recovery from interrupted writes.
- [ ] Save format migration strategies.
- [ ] Additional save file validation.
- [ ] Evaluate multiple expedition save slots.
- [ ] Evaluate automatic checkpoint saving.
- [ ] Persistence of future navigation challenge state.

### Engineering Outcome

Established persistent application state and introduced
structured serialization and restoration of interacting
gameplay systems.

---

## 9. Phase 6 — First Public Alpha Release

**Status: Released**

**Version:** v0.3.0-alpha  
**Release Date:** December 15, 2026

Establish the project's first public software
distribution milestone.

### Completed Activities

- [x] Established a public software engineering portfolio.
- [x] Prepared a Windows development executable.
- [x] Organized required gameplay data.
- [x] Prepared player instructions.
- [x] Prepared a release changelog.
- [x] Established software evaluation terms.
- [x] Included third-party library attribution.
- [x] Conducted pre-release testing.
- [x] Prepared a downloadable ZIP package.
- [x] Published the first GitHub pre-release.
- [x] Established a release versioning convention.

### Continuing Release Improvements

- [ ] Validate builds on additional Windows systems.
- [ ] Improve release packaging repeatability.
- [ ] Expand release validation checklists.
- [ ] Evaluate automated release builds.
- [ ] Produce a recorded gameplay demonstration.
- [ ] Expand public technical documentation.

### Public Development Build

[Download Star Frontier v0.3.0-alpha](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.3.0-alpha)

### Engineering Outcome

Extended the project beyond software implementation
into packaging, dependency attribution, documentation,
version management, release preparation, and public
distribution.

---

## 10. Phase 7 — Interactive Navigation Challenges

**Status: In Development**

Introduce skill-based gameplay alongside strategic
resource management and procedural exploration.

The initial objective is to transform the Helios
Nebula Crossing into a distinctive expedition milestone.

### Navigation Foundation

- [x] Initial navigation challenge design.
- [x] Reusable navigation system concept.
- [x] Initial JSON challenge definitions.
- [x] Environment-specific obstacle concepts.
- [x] Initial ASCII obstacle artwork.
- [x] Standalone navigation prototype.
- [x] Three-lane spacecraft positioning.
- [x] Randomized obstacle generation.
- [x] Initial collision consequences.
- [x] Integration with existing spacecraft state.
- [x] Initial independent navigation playtest.

### Timed Navigation

- [ ] Non-blocking arrow-key input.
- [ ] Time-limited obstacle avoidance.
- [ ] Dynamic countdown presentation.
- [ ] Automatic course maintenance.
- [ ] Progressive response-time difficulty.
- [ ] Improved obstacle generation.
- [ ] Validation of reachable avoidance paths.
- [ ] Navigation interruption conditions.
- [ ] Improved collision feedback.
- [ ] Navigation challenge balancing.

### Helios Nebula Crossing

- [ ] Environment-specific obstacle selection.
- [ ] Plasma storm navigation.
- [ ] Gravitational anomaly navigation.
- [ ] Hazardous stellar phenomena.
- [ ] Unidentified biological obstacles.
- [ ] Sensor interference.
- [ ] Distinct environmental presentation.
- [ ] Integration with expedition progression.
- [ ] Integration with emergency survival.
- [ ] Integration with expedition persistence.

### Asteroid and Debris Fields

- [ ] Short asteroid field challenges.
- [ ] Medium asteroid field challenges.
- [ ] Extended asteroid field challenges.
- [ ] Spacecraft debris field challenges.
- [ ] Procedural obstacle configurations.
- [ ] Encounter-driven navigation challenges.
- [ ] Environment-specific difficulty settings.

### Flight Simulator

- [ ] Dedicated practice mode.
- [ ] Temporary spacecraft configuration.
- [ ] Independent challenge selection.
- [ ] Repeatable challenge testing.
- [ ] Difficulty evaluation.
- [ ] Navigation performance feedback.
- [ ] Isolation from active expedition state.

### Advanced Navigation Presentation

- [ ] Animated ASCII obstacles.
- [ ] Approaching environmental hazards.
- [ ] Continuous spacecraft movement.
- [ ] Multiple simultaneous obstacles.
- [ ] Sequential obstacle avoidance.
- [ ] More advanced collision detection.

### Completion Criteria

- Navigation challenges operate reliably in isolation.
- Players have meaningful opportunities to avoid hazards.
- Collision consequences interact consistently with
  established spacecraft systems.
- Navigation can be integrated without corrupting
  expedition state.
- Difficulty has been evaluated through playtesting.
- Practice mode does not modify active expedition data.

### Engineering Objective

Establish a reusable interactive gameplay system that
can support multiple environments and eventually
transition into graphical navigation.

---

## 11. Phase 8 — Expanded Expedition Gameplay

**Status: Planned**

Increase strategic depth, replayability, and the
consequences of player decisions.

### Captain and Crew Management

- [ ] Captain identity and background.
- [ ] Crew member representation.
- [ ] Specialist crew roles.
- [ ] Crew attributes.
- [ ] Crew-related encounter outcomes.
- [ ] Crew condition and survival.
- [ ] Crew-dependent expedition decisions.

### Expedition Journaling

- [ ] Captain's journal.
- [ ] Significant event history.
- [ ] Discovery records.
- [ ] Expedition milestone tracking.
- [ ] Emergency transmission history.
- [ ] End-of-expedition summary.

### Expanded Exploration

- [ ] Additional frontier locations.
- [ ] Optional exploration opportunities.
- [ ] More varied resource discovery.
- [ ] Expanded trading opportunities.
- [ ] Additional spacecraft classes.
- [ ] More complex encounter decisions.
- [ ] Persistent consequences from player actions.
- [ ] Expanded late-expedition content.

### Replayability

- [ ] Expedition difficulty settings.
- [ ] Additional starting configurations.
- [ ] Expanded procedural variation.
- [ ] Alternative expedition strategies.
- [ ] Improved expedition statistics.
- [ ] Evaluate seeded expedition generation.

### Engineering Objective

Extend the existing simulation through reusable
systems while maintaining consistent application state
and manageable architectural complexity.

---

## 12. Phase 9 — Software Quality and Architectural Refinement

**Status: Ongoing**

Improve maintainability, reliability, and testability
alongside gameplay development.

### Architecture

- [ ] Further decompose the expedition controller.
- [ ] Reduce coupling between gameplay and presentation.
- [ ] Review class and module responsibilities.
- [ ] Improve input abstraction.
- [ ] Centralize applicable validation logic.
- [ ] Improve external data validation.
- [ ] Review exception and error handling.
- [ ] Improve consistency of application state transitions.

### Testing

- [ ] Establish a C++ automated testing framework.
- [ ] Implement resource management unit tests.
- [ ] Implement transaction validation unit tests.
- [ ] Implement navigation boundary tests.
- [ ] Implement encounter eligibility tests.
- [ ] Implement serialization tests.
- [ ] Implement persistence integration tests.
- [ ] Introduce deterministic randomization for testing.
- [ ] Establish repeatable regression test suites.
- [ ] Establish automated build and test workflows.
- [ ] Evaluate code coverage.
- [ ] Evaluate performance where necessary.

### Documentation

- [x] Project overview.
- [x] Development log.
- [x] Engineering case study.
- [x] Player guide.
- [x] Release changelog.
- [x] Software architecture overview.
- [x] Testing and validation overview.
- [x] Development roadmap.
- [ ] Expanded architecture decision records.
- [ ] Additional system diagrams.
- [ ] Expanded gameplay demonstrations.
- [ ] Release-specific testing reports.

### Release Engineering

- [ ] Standardize development and release configurations.
- [ ] Improve reproducible build procedures.
- [ ] Automate applicable packaging operations.
- [ ] Expand dependency licence documentation.
- [ ] Evaluate executable signing for future distribution.
- [ ] Establish repeatable release validation procedures.

### Engineering Objective

Reduce regression risks and establish a maintainable
foundation for continued development.

---

## 13. Phase 10 — Console Edition Completion

**Status: Planned**

Establish a complete, stable, and replayable
console-based game before beginning substantial
graphical development.

### Gameplay Completion

- [ ] Complete expedition progression.
- [ ] Complete major route milestones.
- [ ] Complete integrated navigation challenges.
- [ ] Complete core survival systems.
- [ ] Complete major exploration systems.
- [ ] Complete intended expedition statistics.
- [ ] Refine expedition conclusions.
- [ ] Establish satisfactory encounter variety.
- [ ] Complete resource and economy balancing.
- [ ] Complete player-facing instructions.

### Software Quality

- [ ] Resolve known critical defects.
- [ ] Validate major application state transitions.
- [ ] Complete representative full-length expeditions.
- [ ] Verify emergency survival scenarios.
- [ ] Verify save and load reliability.
- [ ] Establish regression testing for critical systems.
- [ ] Validate release packaging.
- [ ] Conduct external playtesting.
- [ ] Incorporate appropriate player feedback.

### Completion Criteria

- The intended expedition can be completed.
- Multiple viable expedition strategies exist.
- Core gameplay systems interact reliably.
- Major progression-blocking defects are resolved.
- Persistent state behaves consistently.
- The console edition provides a complete gameplay experience.
- Release documentation accurately represents the application.

### Engineering Objective

Establish a mature gameplay and simulation foundation
that can be reused during graphical development.

---

## 14. Phase 11 — Graphical Implementation

**Status: Planned**

Transition the established console gameplay systems
into a graphical application.

### Technology Evaluation

- [ ] Evaluate SFML.
- [ ] Evaluate rendering requirements.
- [ ] Evaluate input handling requirements.
- [ ] Evaluate audio requirements.
- [ ] Evaluate graphical asset management.
- [ ] Select an appropriate graphical architecture.

### Architectural Preparation

- [ ] Separate core simulation from console rendering.
- [ ] Establish presentation-independent gameplay operations.
- [ ] Introduce appropriate input abstractions.
- [ ] Establish reusable application state interfaces.
- [ ] Evaluate graphical screen and scene management.

### Graphical Features

- [ ] Graphical main menu.
- [ ] Spacecraft selection interface.
- [ ] Visual expedition route.
- [ ] Graphical resource management interface.
- [ ] Graphical trading interface.
- [ ] Graphical spacecraft status.
- [ ] Graphical encounter presentation.
- [ ] Animated navigation challenges.
- [ ] Environmental visual effects.
- [ ] Graphical emergency survival interface.
- [ ] Save and load interface.
- [ ] Sound effects and music.

### Engineering Objective

Introduce graphical presentation while preserving
reusable simulation and gameplay functionality.

The graphical implementation should build upon the
established application rather than unnecessarily
reimplementing mature gameplay systems.

---

## 15. Proposed Release Milestones

Future version numbers and feature groupings are
provisional and may change as development progresses.

| Version | Primary Development Focus | Status |
|---|---|---|
| v0.3.0-alpha | First Public Console Preview | Released |
| v0.4.0-alpha | Interactive Navigation | Proposed |
| v0.5.0-alpha | Expanded Exploration and Expedition Depth | Proposed |
| v0.6.0-alpha | Captain and Crew Management | Proposed |
| v0.7.0-alpha | Gameplay Refinement and Persistence Improvements | Proposed |
| v0.8.0-beta | Feature-Complete Console Candidate | Proposed |
| v0.9.0-beta | External Testing and Stabilization | Proposed |
| v1.0.0 | Completed Console Edition | Long-Term Goal |
| Future Graphical Release | Graphical Star Frontier Implementation | Long-Term Goal |

Release decisions will be based on feature maturity,
testing results, and application stability rather than
arbitrary deadlines.

---

## 16. Technical Risk Management

| Risk | Potential Impact | Mitigation Strategy |
|---|---|---|
| Increasing controller complexity | Reduced maintainability | Incremental decomposition |
| Invalid resource state | Gameplay exploits or inconsistent behaviour | Defensive validation and automated testing |
| Unbalanced procedural encounters | Unpredictable gameplay difficulty | Statistical evaluation and playtesting |
| Save format changes | Compatibility issues | Versioning and migration strategies |
| Presentation coupling | Difficult graphical transition | Separate simulation from rendering |
| Navigation complexity | Integration defects | Independent prototyping |
| Feature scope expansion | Delayed completion | Prioritize core milestones |
| Platform-specific behaviour | Distribution issues | Standalone release testing |
| Regression defects | Previously functional systems fail | Repeatable regression tests |
| Proprietary content exposure | Loss of control over game content | Private development and curated public releases |

Risks will be reassessed as development progresses.

---

## 17. Immediate Development Priorities

The current development focus is the interactive
navigation system.

### Priority 1 — Navigation Prototype

- [ ] Refine timed keyboard-driven navigation.
- [ ] Evaluate response windows.
- [ ] Improve obstacle presentation.
- [ ] Ensure fair obstacle configurations.
- [ ] Validate collision consequences.

### Priority 2 — Independent Flight Simulator

- [ ] Establish a dedicated practice mode.
- [ ] Support reusable navigation challenge configurations.
- [ ] Enable repeatable navigation testing.
- [ ] Preserve active expedition state.

### Priority 3 — Expedition Integration

- [ ] Integrate the Helios Nebula Crossing.
- [ ] Introduce asteroid and debris field encounters.
- [ ] Connect navigation outcomes to established survival systems.
- [ ] Validate persistence and interruption behaviour.

### Priority 4 — Software Quality

- [ ] Expand regression testing.
- [ ] Improve separation of concerns.
- [ ] Continue resource and gameplay balancing.
- [ ] Prepare the next public development release.

---

## 18. Roadmap Maintenance

This roadmap is a living development document.

Completed milestones will be recorded as functionality
is implemented and validated.

Planned features may be revised, deferred, or removed
based on technical findings, gameplay evaluation,
project priorities, and development constraints.

Significant implementation details and chronological
development updates are maintained in the development log.

---

## Related Documentation

- [Project Overview](../README.md)
- [Development Log](../DEVLOG.md)
- [Software Architecture](ARCHITECTURE.md)
- [Testing and Validation](TESTING.md)
- [Public Playable Release](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.3.0-alpha)

---

Copyright (c) 2026 Adam Cole. All rights reserved.