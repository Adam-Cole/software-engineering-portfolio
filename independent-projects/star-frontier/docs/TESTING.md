# Star Frontier — Testing and Validation

**Developer:** Adam Cole  
**Current Public Release:** v0.3.0-alpha  
**Last Updated:** December 15, 2026  
**Testing Status:** Active Development

---

## 1. Testing Overview

Star Frontier is developed using an incremental approach
in which gameplay systems are implemented, evaluated,
refined, and gradually integrated into the application.

Testing currently emphasizes manual functional testing,
exploratory playtesting, defect investigation, and
release validation.

Automated unit testing and integration testing are
planned as the application continues to mature.

### Testing Objectives

- Verify correct gameplay functionality.
- Maintain consistent application state.
- Identify invalid resource and economic transactions.
- Evaluate interactions between gameplay systems.
- Prevent regressions in established functionality.
- Evaluate gameplay difficulty and resource balancing.
- Validate expedition persistence.
- Improve application reliability.
- Ensure public development builds are usable.

---

## 2. Testing Methodology

| Testing Approach | Purpose | Status |
|---|---|---|
| Functional Testing | Validate individual gameplay features | Ongoing |
| Exploratory Testing | Identify unexpected behaviour through experimentation | Ongoing |
| Integration Testing | Evaluate interactions between gameplay systems | Manual |
| Regression Testing | Revisit functionality affected by changes | Manual |
| Boundary Testing | Evaluate resource, cargo, and operational limits | Manual |
| Gameplay Playtesting | Evaluate difficulty, pacing, and player decisions | Ongoing |
| Persistence Testing | Verify save and load behaviour | Manual |
| Release Testing | Validate packaged executable and supporting files | Ongoing |
| Automated Unit Testing | Verify isolated application functionality | Planned |
| Automated Integration Testing | Verify interactions between components | Planned |

Testing is performed incrementally throughout development
rather than being reserved exclusively for release preparation.

---

## 3. Development and Testing Environment

| Component | Environment |
|---|---|
| Operating System | Windows 11 |
| Programming Language | C++17 |
| Compiler | GCC / G++ |
| Development Environment | MSYS2 UCRT64 |
| Editor | Visual Studio Code |
| Version Control | Git |
| Application Interface | Windows Console |
| Public Distribution | GitHub Releases |

The current public release targets Windows.

Additional operating system compatibility testing remains
a future consideration.

---

## 4. Functional Testing Coverage

The following table summarizes the major gameplay systems
that have been exercised during development.

This is a record of manual testing activity, not a
formal automated test coverage report.

| System | Validation Focus | Current Status |
|---|---|---|
| Main Menu | Navigation and available options | Exercised |
| Expedition Initialization | Spacecraft and starting supplies | Exercised |
| Spacecraft Management | State and operational condition | Exercised |
| Resource Management | Consumption and availability | Exercised |
| Cargo Management | Capacity and resource collection | Exercised |
| Trading | Purchasing, selling, and market conditions | Exercised |
| Route Management | Checkpoint arrival and progression | Exercised |
| Autopilot | Automated travel and interruptions | Exercised |
| Encounters | Selection and outcome resolution | Exercised |
| Resource Scanning | Active resource discovery | Exercised |
| Hull Maintenance | Damage and repair operations | Exercised |
| Emergency Survival | Distress beacon and survival conditions | Exercised |
| Save and Load | Expedition state restoration | Exercised |
| Console Presentation | Formatting and Windows compatibility | Exercised |
| Interactive Navigation | Standalone prototype behaviour | Experimental |

Exercised indicates that a system has been used or
evaluated during development. It does not imply that
every possible execution path has been verified.

---

## 5. Expedition Playtesting

Full and shortened expeditions are used to evaluate
interactions between navigation, resource consumption,
trading, exploration, and emergency survival.

### Playtest 001 — Initial Encounter-Enabled Expedition

**Date:** December 10, 2026

**Objective:** Evaluate the first integrated procedural
encounter system within an active expedition.

| Metric | Result |
|---|---|
| Destination | New Eden |
| Planned Route Distance | 1,000 LY |
| Distance Achieved | Approximately 280 LY |
| Expedition Progress | 28% |
| Destination Reached | No |
| Encounter System | Operational |

### Observations

- Procedural encounters operated within the expedition.
- The initial gameplay loop was playable.
- Resource availability required further balancing.
- Natural resource discoveries presented opportunities
  for expanded resource collection mechanics.

### Development Outcomes

The playtest informed subsequent development of:

- Expanded resource harvesting.
- Player-controlled collection quantities.
- Cargo jettisoning.
- Additional resource management improvements.

The exact cause of expedition failure was not recorded.

---

### Playtest 002 — Cargo and Resource Management

**Objective:** Evaluate expanded resource acquisition
and survival mechanics during a longer expedition.

| Metric | Result |
|---|---|
| Planned Route Distance | 1,000 LY |
| Route Progress Achieved | Approximately 590 LY |
| Expedition Progress | 59% |
| Destination Reached | No |

### Observations

A cargo management defect was discovered that allowed
certain resource transactions to bypass intended
capacity restrictions.

The resulting expedition performance could not be
treated as a reliable indicator of gameplay balance.

### Development Outcomes

- Reviewed resource transaction logic.
- Corrected cargo capacity validation.
- Improved consistency between resource purchasing
  and spacecraft inventory management.

This playtest demonstrated the importance of validating
simulation rules before interpreting balancing results.

---

### Playtest 003 — Advanced Survival and Emergency Systems

**Objective:** Evaluate expedition progression and
emergency survival following resource management
improvements.

| Metric | Result |
|---|---|
| Planned Route Distance | 1,000 LY |
| Distance Achieved | Approximately 970 LY |
| Expedition Progress | 97% |
| Destination Reached | No |
| Primary Failure Condition | Fuel depletion |
| Distress Beacon | Successfully exercised |

### Observations

- The expedition progressed substantially farther
  than the earlier recorded playtests.
- Fuel depletion prevented final destination arrival.
- Emergency survival functionality remained available
  after propulsion became unavailable.
- Distress beacon functionality was exercised.

### Development Outcomes

- Continued evaluation of resource balancing.
- Further consideration of emergency rescue scenarios.
- Identification of additional opportunities for
  survival gameplay.

A successful full-length expedition has not yet been
established by these recorded playtests.

---

## 6. Persistence Testing

Save and load functionality was evaluated using a
shortened test expedition.

### Test SAVE-001 — Restore Active Expedition

**Objective:** Verify that an expedition can be saved,
closed, and successfully restored.

| Test Condition | Result |
|---|---|
| Expedition Type | Shortened Test Expedition |
| Planned Route Distance | 400 LY |
| Saved Route Progress | 80 LY |
| Save Location | Trading Station |
| Save Operation | Successful |
| Load Operation | Successful |
| Expedition Restoration | Successful |

### Validation Scope

The test evaluated the restoration of an active
expedition, including spacecraft configuration,
resource inventory, and expedition progress.

### Observations

The saved expedition was successfully restored during
manual testing.

Additional targeted tests are required to independently
verify every persisted field and failure condition.

### Future Persistence Test Cases

- Missing save file.
- Empty save file.
- Malformed JSON.
- Unsupported save format version.
- Invalid spacecraft state.
- Invalid resource quantities.
- Invalid checkpoint distances.
- Duplicate station records.
- Interrupted save operation.
- Insufficient filesystem permissions.
- Encounter history restoration.
- Trading station inventory restoration.
- Compatibility between application versions.

---

## 7. Defect Investigation and Resolution

Defects are evaluated according to their observed
behaviour, underlying cause, corrective action, and
potential regression impact.

### BUG-001 — Cargo Capacity Validation

**Category:** Resource Management  
**Impact:** Gameplay Integrity  
**Status:** Correction Implemented

#### Observed Behaviour

Certain resource purchasing operations allowed the
spacecraft to exceed its intended cargo capacity.

#### Root Cause

Resource transaction handling was inconsistent across
resource categories, allowing an inventory modification
to bypass the intended validation sequence.

#### Resolution

- Improved transaction validation.
- Applied cargo capacity checks before relevant
  inventory modifications.
- Improved consistency across resource categories.

#### Regression Considerations

- Purchases that exactly fill remaining capacity.
- Purchases exceeding remaining capacity.
- Purchases exceeding available credits.
- Zero and negative quantities.
- Resource collection at maximum capacity.
- Resource acquisition following cargo jettisoning.

---

### BUG-002 — Checkpoint Arrival Handling

**Category:** Navigation  
**Impact:** Expedition Progression  
**Status:** Correction Implemented

#### Observed Behaviour

Variable travel speeds introduced edge cases around
checkpoint arrival and travel distance calculations.

#### Root Cause

Travel operations needed to account for the remaining
distance to the next checkpoint rather than assuming
that every travel operation could advance its full
configured distance.

#### Resolution

Travel distance is constrained by applicable checkpoint
and destination boundaries.

#### Regression Considerations

- Arrival using different propulsion settings.
- Arrival when the remaining distance is shorter
  than the configured travel distance.
- Arrival at the final destination.
- Autopilot interruption at checkpoints.
- Encounter handling immediately before and after arrival.

---

### BUG-003 — Final Transmission Input

**Category:** User Input  
**Impact:** Expedition Conclusion  
**Status:** Correction Implemented

#### Observed Behaviour

Final expedition transmission input could be affected
by previously buffered console input.

#### Root Cause

Interaction between formatted input operations and
line-based input handling.

#### Resolution

Improved input handling to ensure that the final
transmission is captured correctly.

#### Regression Considerations

- Single-word transmissions.
- Multi-word transmissions.
- Empty input.
- Input following numeric menu selections.
- Input following other gameplay actions.

---

### BUG-004 — Windows Console Formatting

**Category:** Platform Compatibility  
**Impact:** User Interface  
**Status:** Correction Implemented

#### Observed Behaviour

ANSI formatting sequences were not consistently
interpreted when launching the application directly
through Windows.

#### Resolution

Introduced Windows-specific console initialization
to support virtual terminal formatting.

#### Regression Considerations

- Launching through the development terminal.
- Launching directly from Windows File Explorer.
- Colour-coded warnings.
- Console screen clearing.
- Terminal formatting restoration.

---

### BUG-005 — Persistent Grey Main Menu Formatting

**Date:** December 15, 2026  
**Category:** User Interface  
**Impact:** Presentation  
**Status:** Root Cause Identified; Correction Proposed

#### Observed Behaviour

During pre-release testing, the disabled Continue
Expedition option caused subsequent menu options,
input prompts, and menu redraws to appear grey when
no saved expedition existed.

#### Root Cause

Conditional rendering applied grey ANSI terminal
formatting without restoring the default colour.

#### Corrective Action

- Restore default terminal formatting immediately
  after rendering the disabled option.
- Initialize default formatting when displaying
  the main menu.

#### Regression Considerations

- Main menu with no saved expedition.
- Main menu with an existing saved expedition.
- Repeated menu redraws.
- Returning to the main menu from other screens.
- Correct formatting of subsequent input prompts.

#### Engineering Lesson

Shared presentation state must be restored after
conditional formatting operations to prevent unintended
side effects in subsequent application output.

---

## 8. Boundary and Negative Testing

Boundary testing is particularly important because
the simulation depends on interacting numerical
resource and operational constraints.

The following cases form part of the planned
regression test catalogue.

| Test ID | Scenario | Expected Behaviour |
|---|---|---|
| RES-001 | Purchase zero resources | Reject invalid transaction |
| RES-002 | Purchase negative resources | Reject invalid transaction |
| RES-003 | Purchase beyond available credits | Reject without modifying state |
| RES-004 | Purchase beyond cargo capacity | Reject without modifying state |
| RES-005 | Fill cargo capacity exactly | Accept valid transaction |
| RES-006 | Remove more resources than available | Prevent negative inventory |
| RES-007 | Collect resources with full cargo | Respect available capacity |
| RES-008 | Jettison unavailable resources | Prevent invalid inventory |
| NAV-001 | Travel with insufficient fuel | Prevent unsupported travel |
| NAV-002 | Travel with insufficient life support | Apply appropriate survival handling |
| NAV-003 | Travel beyond checkpoint | Constrain route advancement |
| NAV-004 | Travel beyond destination | Prevent route overshoot |
| HULL-001 | Repair without spare parts | Prevent unsupported repair |
| HULL-002 | Repair near maximum integrity | Prevent integrity overflow |
| HULL-003 | Travel with crippled spacecraft | Apply operational restrictions |
| HULL-004 | Hull integrity reaches zero | Apply expedition failure handling |
| ECO-001 | Purchase unavailable market stock | Reject unsupported purchase |
| ECO-002 | Sell unavailable cargo | Reject unsupported sale |
| SAVE-001 | Restore valid expedition | Reconstruct saved state |
| SAVE-002 | Load malformed save file | Report failure safely |
| SAVE-003 | Load unsupported save version | Reject unsupported format |
| UI-001 | Render disabled menu option | Restore default formatting |

These cases define expected behaviour. Their inclusion
does not indicate that every case has already passed.

---

## 9. Procedural Encounter Testing

The procedural encounter system introduces additional
testing requirements because its behaviour depends on
random selection and expedition state.

### Validation Areas

- Encounter data loading.
- Eligibility filtering.
- Progress-dependent availability.
- Repeatability restrictions.
- Encounter cooldowns.
- Resource-specific searches.
- Weighted encounter selection.
- Weighted outcome selection.
- Resource and hull effects.
- Encounter history persistence.

### Planned Improvements

Introduce deterministic random seeds to support
repeatable encounter scenarios.

Future automated tests should evaluate:

- Encounters that must not appear before eligible progress.
- Unique encounters that must not repeat.
- Repeatable encounters respecting cooldown requirements.
- Resource searches returning appropriate encounters.
- Invalid encounter definitions being handled safely.
- Selection frequencies across large sample sizes.

Statistical testing should evaluate whether observed
selection distributions are consistent with configured
weights within an appropriate tolerance.

---

## 10. Interactive Navigation Prototype Testing

**Status: Experimental**

Interactive navigation challenges are being developed
independently of the main expedition.

### Initial Prototype Evaluation

The initial prototype introduced:

- Three-lane spacecraft positioning.
- Randomized obstacles.
- ASCII obstacle presentation.
- Player-controlled manoeuvres.
- Collision consequences.
- Integration with existing spacecraft resources
  and hull condition.

### Playtest Findings

The initial turn-based implementation provided a
functional foundation for obstacle avoidance.

However, unlimited response time reduced the intended
sense of urgency and made navigation feel too similar
to existing menu-driven gameplay.

### Design Response

Development shifted toward timed keyboard-driven
navigation with progressive difficulty.

### Planned Navigation Tests

| Test ID | Scenario | Expected Behaviour |
|---|---|---|
| INT-001 | Move left from centre lane | Move to left lane |
| INT-002 | Move right from centre lane | Move to right lane |
| INT-003 | Move beyond outer lane | Prevent invalid position |
| INT-004 | Maintain current course | Preserve current lane |
| INT-005 | Response window expires | Maintain current course |
| INT-006 | Avoid obstacle successfully | Prevent collision damage |
| INT-007 | Collide with obstacle | Apply configured consequences |
| INT-008 | Insufficient navigation resources | Apply appropriate interruption |
| INT-009 | Spacecraft becomes crippled | Interrupt unsupported navigation |
| INT-010 | Spacecraft is destroyed | Terminate challenge |
| INT-011 | Complete all challenge stages | Report successful completion |
| INT-012 | Generate obstacle configuration | Ensure a valid avoidance path |
| INT-013 | Complete practice challenge | Preserve active expedition state |

The timed navigation implementation requires additional
validation before integration into the main expedition.

---

## 11. Gameplay Balancing

Gameplay balancing is treated separately from
functional correctness.

A system can behave correctly according to its
implementation while still producing an undesirable
player experience.

### Balancing Considerations

- Starting spacecraft configurations.
- Initial financial resources.
- Cargo capacity.
- Resource consumption.
- Propulsion efficiency.
- Trading prices and inventory.
- Encounter frequency.
- Resource discovery opportunities.
- Hull damage and maintenance requirements.
- Emergency survival conditions.
- Navigation challenge difficulty.

### Proposed Playtest Metrics

| Metric | Purpose |
|---|---|
| Expedition Completion Rate | Evaluate overall difficulty |
| Route Progress at Failure | Identify recurring progression barriers |
| Primary Failure Condition | Identify resource and survival bottlenecks |
| Expedition Duration | Evaluate gameplay pacing |
| Resource Consumption | Evaluate supply requirements |
| Trading Frequency | Evaluate economic relevance |
| Encounter Frequency | Evaluate exploration pacing |
| Hull Damage Sustained | Evaluate maintenance requirements |
| Rescue Outcomes | Evaluate emergency survival behaviour |
| Navigation Success Rate | Evaluate interactive challenge difficulty |

Additional playtests are required before drawing
reliable statistical conclusions about overall
gameplay difficulty.

---

## 12. Release Testing

### Public Release

**Version:** v0.3.0-alpha  
**Release Date:** December 15, 2026  
**Platform:** Windows x64

The first public release introduced a formal
software packaging and distribution workflow.

### Release Preparation Activities

- Prepared a Windows executable.
- Organized required runtime gameplay data.
- Prepared player instructions.
- Prepared a release-specific changelog.
- Established software evaluation terms.
- Included third-party library attribution.
- Prepared a downloadable ZIP archive.
- Published the development preview through GitHub Releases.

### Release Validation Checklist

The following checklist should be applied to each
public development build.

- [ ] Compile the intended release configuration.
- [ ] Verify the application launches successfully.
- [ ] Verify required gameplay data is present.
- [ ] Verify main menu behaviour with and without save data.
- [ ] Verify expedition initialization.
- [ ] Verify representative trading and encounter operations.
- [ ] Verify saving and loading.
- [ ] Verify console formatting.
- [ ] Verify documentation matches the released executable.
- [ ] Review third-party licence requirements.
- [ ] Remove personal save files and development artifacts.
- [ ] Extract and test the packaged archive.
- [ ] Test on a Windows system without the development environment.
- [ ] Verify the published download link.
- [ ] Download and test the published release artifact.

Checklist completion should be recorded for each release
rather than assumed from previous development testing.

---

## 13. Planned Automated Testing Strategy

As the application matures, automated testing will
be introduced to improve repeatability and reduce
regression risks.

### Unit Testing

Initial candidates include:

- Resource inventory operations.
- Cargo capacity calculations.
- Financial transaction validation.
- Propulsion calculations.
- Hull damage and repair calculations.
- Route and checkpoint calculations.
- Encounter eligibility rules.
- Serialization and deserialization.

### Integration Testing

Integration tests should evaluate interactions between:

- Spacecraft and trading stations.
- Spacecraft and encounter outcomes.
- Navigation and resource consumption.
- Hull maintenance and operational restrictions.
- Save management and expedition restoration.
- Navigation challenges and spacecraft state.

### Testability Improvements

- Separate gameplay logic from console presentation.
- Reduce dependencies on interactive input.
- Introduce deterministic randomization.
- Support controlled test configurations.
- Use temporary directories for persistence tests.
- Evaluate an appropriate C++ testing framework.
- Introduce repeatable automated build and test workflows.

Potential testing frameworks include Catch2 and GoogleTest.

A final testing framework has not yet been selected.

---

## 14. Current Limitations

- Testing is predominantly manual.
- Automated code coverage has not been established.
- Formal performance benchmarks have not been established.
- Complete cross-platform compatibility has not been verified.
- Gameplay balancing remains under development.
- Save compatibility across future versions is not established.
- Interactive navigation requires further testing.
- Some historical playtests lack complete configuration records.

These limitations are documented to provide an accurate
representation of the application's current maturity.

---

## 15. Quality Assurance Philosophy

Star Frontier is developed through iterative implementation,
testing, defect investigation, and refinement.

The objective is not simply to introduce additional
features, but to ensure that new functionality integrates
reliably with established application systems.

Defects are treated as opportunities to identify weaknesses
in validation, state management, architecture, or testing
methodology.

As the application grows, repeatable testing and improved
separation of concerns will become increasingly important
to maintaining software quality.

---

## Related Documentation

- [Project Overview](../README.md)
- [Development Log](../DEVLOG.md)
- [Software Architecture](ARCHITECTURE.md)
- [Development Roadmap](ROADMAP.md)
- [Public Playable Release](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.3.0-alpha)

---

Copyright (c) 2026 Adam Cole. All rights reserved.