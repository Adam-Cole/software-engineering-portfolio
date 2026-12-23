# Software Engineering Portfolio

### Adam Cole | Software Development, Data Science & Engineering

![Education](https://img.shields.io/badge/Education-Bachelor_of_Computer_Science-blue)
![GPA](https://img.shields.io/badge/GPA-3.93-green)
![Location](https://img.shields.io/badge/Location-Calgary,_Alberta-red)

Welcome to my software engineering portfolio.

This repository showcases a collection of my professional,
independent, and academic software development projects.

Rather than simply presenting completed applications, this
portfolio provides insight into the engineering behind them,
including software architecture, implementation decisions,
testing, debugging, analytical methodologies, and development
progress.

My interests span software engineering, full-stack web
development, data science, machine learning, and database
systems.

---

## Portfolio Overview

| Project | Primary Focus | Status |
|---|---|---|
| Star Frontier | Software Engineering & Systems Development | Graphical Alpha Released |
| Angie Woon Hope Society | Full-Stack Web Development & Payment Integration | Ongoing |
| Customer Contact Optimization | Machine Learning & Predictive Analytics | Completed |
| Data Warehouse and ETL Pipeline | Data Engineering & Databases | Documentation in Progress |
| Magic: The Gathering Classification | Machine Learning & Text Classification | Documentation in Progress |
| Playing Card Classification | Deep Learning & Computer Vision | Documentation in Progress |

---

# Independent Projects

## Star Frontier

### An Interstellar Survival and Exploration Game

**C++17 · SFML 3 · JSON · Software Architecture · Real-Time Simulation**

![Status](https://img.shields.io/badge/Status-Active_Development-orange)
![Release](https://img.shields.io/badge/Release-v0.5.0--alpha-green)
![Platform](https://img.shields.io/badge/Platform-Windows_x64-blue)

An original science-fiction survival and exploration game by Puzzle Box Games.
Lead an expedition across 1,000 light-years of space, balancing limited resources,
uncertain encounters, dynamic trading and dangerous navigation challenges.

The project progressed from a playable console simulation to an integrated
2D graphical game while retaining its shared C++ gameplay logic. The first
public graphical alpha is now available.

[![Download Graphical Alpha](https://img.shields.io/badge/Download-Graphical_Alpha-2EA44F?style=for-the-badge&logo=github)](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.5.0-alpha)

![Star Frontier graphical expedition dashboard](independent-projects/star-frontier/screenshots/graphical/expedition.jpg)

*Graphical expedition dashboard — spacecraft status, travel controls, resource endurance and navigation.*

### Graphical Release — v0.5.0-alpha

- Three playable spacecraft with distinct propulsion, handling, cargo and weapon characteristics.
- Interactive trading, resource recovery, emergency rescue and hull maintenance.
- Real-time Helios and asteroid navigation, asteroid gunner mode and a dedicated flight simulator.
- Named saves, Expedition History and Captain's Log.
- Persistent wrecks, finite salvage and final transmissions from previous failed expeditions.
- Animated studio introduction, cinematic New Eden arrival and contextual music and sound effects.

[View more gameplay screenshots](independent-projects/star-frontier/README.md#gameplay-screenshots)

### Technical Highlights

- Modular, object-oriented C++ architecture with shared simulation logic and an SFML presentation layer.
- Data-driven JSON encounter generation, weighted outcomes and dynamic markets.
- Fixed-step interactive flight simulation and class-specific gameplay profiles.
- Persistent state across saved expeditions and subsequent playthroughs.
- Transaction validation, cargo capacity constraints and failure-aware persistence.
- Iterative playtesting, targeted regression tests and release packaging for Windows.

### Project Resources

- [Project Overview](independent-projects/star-frontier/README.md)
- [Engineering Case Study (PDF)](independent-projects/star-frontier/docs/Star_Frontier_Engineering_Case_Study.pdf)
- [Software Architecture](independent-projects/star-frontier/docs/ARCHITECTURE.md)
- [Testing and Validation](independent-projects/star-frontier/docs/TESTING.md)
- [Development Roadmap](independent-projects/star-frontier/docs/ROADMAP.md)
- [Development Log](independent-projects/star-frontier/DEVLOG.md)
- [Latest Graphical Release](https://github.com/Adam-Cole/software-engineering-portfolio/releases/tag/star-frontier-v0.5.0-alpha)

The underlying source code is maintained privately to protect
the project's intellectual property. Technical walkthroughs
and demonstrations are available upon request.

---

# Professional Projects

## Angie Woon Hope Society

### Full-Stack Website and Payment Integration

**JavaScript · HTML · CSS · Node.js · Express · Stripe · Render**

A customer-facing website developed for a charitable
organization to support fundraising, merchandise sales,
event promotion, and community engagement.

I am responsible for the application's design, development,
deployment, payment integration, and ongoing improvements.

### Technical Highlights

- Full-stack web application development.
- E-commerce and shopping functionality.
- Stripe Checkout integration.
- Donation processing functionality.
- Cloud deployment and configuration.
- Client requirements analysis.
- Third-party service integration.
- Client account ownership and technical handover.
- Production troubleshooting.

### Project Resources

- [Project Overview](professional-projects/angie-woon-hope-society/README.md)
- [Software Design](professional-projects/angie-woon-hope-society/SOFTWARE_DESIGN.md)

---

# Academic Projects

## Customer Contact Optimization

### Business-Driven Machine Learning and Predictive Analytics

**Python · Scikit-learn · Pandas · NumPy**

A machine learning application designed to identify
profitable customer contact opportunities while minimizing
unnecessary marketing expenses.

Rather than evaluating models exclusively through predictive
accuracy, the project incorporates financial considerations
into the decision-making process.

### Technical Highlights

- Analysis of 36,171 labelled customer records.
- Comparison of four classification algorithms.
- Stratified five-fold cross-validation.
- Hyperparameter optimization.
- Cost-sensitive financial decision logic.
- Model persistence and reusable prediction workflows.
- Synthetic dataset generation.

### Key Findings

A fresh evaluation of untuned models on held-out data
demonstrated:

| Metric | Result |
|---|---:|
| Best Profit-Based Model | Random Forest |
| Simulated Net Profit | $25,181.92 |
| Reduction in Customer Contacts | 92.62% |
| Predictor Features | 35 |
| Classification Models Compared | 4 |

Random Forest generated greater simulated profitability
than Logistic Regression despite achieving lower
classification accuracy.

These results demonstrate the importance of aligning
machine learning evaluation with business objectives.

Financial results are simulated and do not represent
actual campaign revenue.

![Model Profitability Comparison](academic-projects/customer-contact-optimization/charts/model-profit.png)

### Project Resources

- [Project Overview](academic-projects/customer-contact-optimization/README.md)
- [Technical Methodology](academic-projects/customer-contact-optimization/METHODOLOGY.md)
- [Results and Analysis](academic-projects/customer-contact-optimization/RESULTS.md)

---

## Data Warehouse, ETL & Predictive Analytics

**Academic Team Project | Advanced Databases | Mount Royal University**

A relational data engineering and predictive analytics project
involving the integration, validation and analysis of over
209,000 student performance records.

The project demonstrates relational database design, SQL-based
ETL, automated data quality validation, exception reporting,
exploratory data analysis and predictive modelling using
linear regression.

**Technologies:** Python, SQL, MariaDB, pandas, NumPy,
SQLAlchemy, scikit-learn, Matplotlib, Seaborn

**Key Skills:**

- Relational database design
- ETL pipeline development
- Data integrity and validation
- Exception reporting
- Exploratory data analysis
- Predictive modelling

[View Technical Showcase](./data-warehouse-etl/README.md)

---

## Magic: The Gathering Text Classification

**Python · PyTorch · Machine Learning**

A multi-stage machine learning pipeline designed to predict
card attributes from textual information.

The project explores sequential prediction, classification,
and relationships between multiple target attributes.

Detailed technical documentation is currently being prepared.

---

## Playing Card Image Classification

**Python · PyTorch · Convolutional Neural Networks**

A computer vision project implementing a convolutional
neural network to classify playing card images across
53 categories.

Detailed technical documentation is currently being prepared.

---

# Technical Skills

| Area | Technologies and Concepts |
|---|---|
| Programming | Python, C++, C, Java, JavaScript, SQL |
| Web Development | HTML, CSS, Node.js, Express, REST APIs |
| Data Science | Scikit-learn, PyTorch, Pandas, NumPy, Matplotlib |
| Databases | MySQL, MariaDB, MongoDB, Relational Database Design |
| Software Engineering | Modular Architecture, OOP, Testing, Debugging, Serialization |
| Data Engineering | ETL, Data Warehousing, Data Validation |
| Development Tools | Git, GitHub, VS Code, Windows, Linux, MSYS2 |
| Deployment and Integration | Render, Stripe, GitHub Releases |

---

# Engineering Approach

Across my projects, I aim to emphasize:

- Clear separation of responsibilities.
- Maintainable and extensible software architecture.
- Practical problem-solving.
- Data-driven decision-making.
- Defensive programming and validation.
- Iterative testing and improvement.
- Meaningful technical documentation.
- Understanding the reasoning behind implementation decisions.
- Ownership and accountability throughout development.

This portfolio is continuously evolving as I develop new
applications, explore unfamiliar technologies, and improve
my existing projects.

---

# Education

**Bachelor of Computer Science**

Mount Royal University — Calgary, Alberta

Graduated in 2025 | GPA: 3.93

### Relevant Areas of Study

- Artificial Intelligence
- Machine Learning
- Advanced Databases
- Database Systems
- Statistics
- Operating Systems
- Software Engineering
- Web Development

---

# About Me

Before pursuing computer science, I spent approximately
20 years working in exterior construction.

That experience provided a strong foundation in leadership,
collaboration, client communication, practical problem-solving,
and accountability.

I now bring those same qualities to software development,
combining professional experience with a genuine enthusiasm
for technology and continuous learning.

I am currently seeking opportunities in software development,
data science, data analytics, machine learning, and related
technical fields.

---

# Professional Links

[![GitHub](https://img.shields.io/badge/GitHub-Adam_Cole-181717?style=for-the-badge&logo=github)](https://github.com/Adam-Cole)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Adam_Cole-0077B5?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/adam-cole-959b89337/)

---

Copyright (c) 2026 Adam Cole.

Individual projects may be subject to separate licensing
and distribution terms.
