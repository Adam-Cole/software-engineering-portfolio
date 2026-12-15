# Star Frontier

### An Interstellar Survival and Exploration Game

**Independent Software Engineering Project | Active Development**

Star Frontier is an original science-fiction survival and exploration game developed in C++17, inspired by 
the resource management, decision-making and emergent storytelling of classic expedition games.

The project serves as both a creative endeavour and a practical application of software engineering principles, 
including modular architecture, object-oriented programming, data-driven systems, persistent application state, 
defensive programming and iterative development.

The game is currently being developed as a fully playable console application, with plans to transition to 
a graphical implementation once its core gameplay systems have matured.

---

## Repository Purpose

This repository provides a technical showcase of Star Frontier's ongoing development, including its software 
architecture, engineering decisions, development history, testing methodology and future roadmap.

The underlying game source code is maintained in a private repository to protect the project's intellectual 
property.

Technical walkthroughs, implementation discussions and live demonstrations are available upon request.

---

**Developer:** Adam Cole

# Star Frontier

**The comforts of civilized space are behind you. The unknown lies ahead.**

Star Frontier is a science fiction survival and exploration game inspired by the classic *Oregon Trail*. As 
captain of an interstellar spacecraft, you must lead an expedition across 1,000 light-years of increasingly 
unexplored space in hopes of reaching the distant colony of New Eden.

Prepare your ship, manage limited resources, trade with frontier settlements, investigate mysterious 
discoveries and survive the unpredictable dangers of deep space. Every decision matters, from the supplies 
you purchase before departure to the risks you take when survival is uncertain.

Beyond the boundaries of civilized space lie abandoned spacecraft, resource-rich worlds, wandering travellers 
and strange anomalies that defy explanation. No two expeditions are quite the same, and reaching your 
destination is never guaranteed.

---

## Key Features

- **Expedition Customization:** Choose your spacecraft, manage your starting credits and outfit your ship 
								according to your preferred survival strategy.
- **Resource Management:** Balance fuel, oxygen, food, water, spare parts and limited cargo capacity.
- **Dynamic Trading Economy:** Visit frontier settlements with randomized commodity prices, shortages, 
							   surpluses and limited inventories.
- **Exploration:** Venture beyond the established route in search of valuable resources and unexpected 
				   discoveries.
- **Random Encounters:** Experience a growing library of discoveries, hazards, opportunities and 
						 mysterious anomalies with weighted outcomes.
- **Strategic Decision-Making:** Decide whether potential discoveries are worth the time, resources 
								 and risks involved in investigating them.
- **Autopilot Navigation:** Automate routine travel while retaining control over important expedition decisions.
- **Expedition Beacons:** If your journey ends prematurely, leave behind a final message for those who may follow.

---

## Technical Overview

Star Frontier is developed in C++17 using a modular, object-oriented architecture. The project separates 
spacecraft management, navigation, trading, encounter generation and input handling into independent components.

A data-driven encounter system uses JSON to define encounter descriptions, probabilities, outcomes, resource 
effects and repeatability rules. This allows new content to be introduced without modifying or recompiling 
the core game engine.

### Technologies and Programming Concepts

- C++17
- Object-oriented programming (OOP)
- Standard Template Library (STL)
- JSON data processing with nlohmann/json
- Weighted random selection
- Procedural encounter generation
- Dynamic inventory and economic systems
- Cross-platform terminal input handling
- Modular software architecture
- Git version control

---

## Development Status

**Status:** Active Development  
**Current Phase:** Playable Console Prototype

Star Frontier is currently in active development as a playable text-based game. The initial development 
focus is on establishing a complete, engaging and replayable survival experience before transitioning to 
a graphical interface.

### Development Roadmap

- [x] Core expedition mechanics
- [x] Ship customization and outfitting
- [x] Resource and cargo management
- [x] Route and checkpoint system
- [x] Autopilot navigation
- [x] Dynamic trading economy
- [x] JSON-driven encounter engine
- [x] Off-route exploration
- [x] Active resource scanning
- [x] Encounter history and cooldowns
- [x] Unlimited resource harvesting
- [x] Cargo jettisoning
- [x] Hull repairs
- [x] Emergency survival mechanics
- [ ] Captain's journal
- [x] Save and load expeditions
- [ ] Captain backgrounds
- [ ] Specialist crew members
- [ ] Expanded encounter library
- [ ] Gameplay balancing
- [ ] Graphical interface using SFML

---

## Development Log

Follow the project's development milestones, architectural decisions, gameplay improvements and 
playtesting results in the [Development Log](DEVLOG.md).

---

## Developer

**Adam Cole**

Bachelor of Computer Science

Star Frontier is an independent software development project combining a passion for video games, 
science fiction, and software engineering.

---

*The frontier is vast. Your supplies are limited. How far will you make it?*