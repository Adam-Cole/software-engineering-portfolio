# Angie Woon Hope Society
## Software Engineering & Technical Design Document

**Developed by:** Adam Cole, B.Sc. Computer Science  
**Project type:** Client-based full-stack web application  
**Version:** 1.0  
**Last updated:** December 15, 2026  
**Status:** Deployed — ongoing development and maintenance

---

## 1. Executive Summary

The Angie Woon Hope Society website is a full-stack web application developed to support the digital presence of a charitable organization. It provides a centralized platform for communicating the organization's mission, promoting fundraising events, selling merchandise, accepting donations, and encouraging community participation.

The application integrates a responsive web interface, a Node.js and Express backend, structured JSON data sources, and Stripe Checkout. Its architecture emphasizes usability, security, maintainability, cost-effective deployment, and organizational ownership.

The project demonstrates practical software engineering in a real-world client environment, encompassing requirements gathering, system design, implementation, integration, deployment, troubleshooting, and maintenance.

## 2. Project Objectives

- Establish a professional online presence.
- Communicate the organization's mission and charitable initiatives.
- Promote fundraising events and community participation.
- Facilitate secure financial donations and merchandise purchases.
- Minimize infrastructure and operational costs.
- Maintain an extensible and maintainable codebase.
- Ensure the organization retains ownership of production infrastructure and financial services.

## 3. Project Scope

| Component | Purpose |
|---|---|
| Home | Introduce the organization and its initiatives. |
| About | Communicate the organization's background and mission. |
| Events | Display fundraising event information. |
| Shop | Browse and purchase merchandise. |
| Shopping Cart | Manage merchandise selections before checkout. |
| Donations | Initiate financial contributions through Stripe. |
| Prize Donations | Encourage community prize contributions. |
| Backend Services | Serve application data and integrate payment services. |

Non-functional objectives include usability, responsiveness, security, reliability, maintainability, extensibility, and affordability.

## 4. Technology Stack

| Technology | Application |
|---|---|
| HTML5 | Webpage structure |
| CSS3 | Styling and responsive layouts |
| JavaScript | Client-side application logic |
| Node.js | Server-side runtime |
| Express.js | Web server and HTTP endpoints |
| JSON | Structured application data |
| Stripe API / Checkout | Hosted payment processing |
| Git / GitHub | Version control and source management |
| Render | Cloud application hosting |

### 4.1 Technology Selection Rationale

JavaScript across the frontend and backend reduces language overhead. Express provides lightweight routing and external service integration. JSON storage avoids unnecessary database infrastructure for small, relatively static datasets. Stripe delegates sensitive payment collection to a specialized provider.

## 5. System Architecture

The application follows a client-server architecture with logical separation between presentation, application logic, data storage, and external services.

```mermaid
flowchart TD
    U[Website visitors] -->|HTTPS| F[Browser: HTML, CSS, JavaScript]
    F -->|HTTP / JSON| B[Node.js / Express on Render]
    B --> D[(JSON content files)]
    B --> C[Environment configuration]
    B -->|Stripe API| S[Stripe Checkout]
    F -->|Hosted checkout redirect| S
    G[GitHub repository] -->|Deployment| B
```

*Figure 1. Logical system architecture.*

| Layer | Responsibility |
|---|---|
| Presentation | Interface rendering and user interactions |
| Application | Request processing and business logic |
| Data | Structured event and product information |
| External services | Hosting, source management, and payments |

## 6. Application Design

### 6.1 Frontend

HTML, CSS, and JavaScript provide the presentation layer. Client-side logic handles dynamic content rendering, merchandise selection, cart interactions, and communication with backend services. Separating structured content from markup simplifies updates.

### 6.2 Backend

The Express backend serves frontend resources, exposes application data, processes checkout requests, creates Stripe Checkout sessions, manages environment configuration, and handles integration errors. Privileged payment operations remain server-side.

### 6.3 Logical Project Structure

The following is illustrative; verify exact paths against the repository.

```text
angie-woon-hope-society-website/
├── public/              # Frontend resources
├── data/                # Structured content
│   ├── events.json
│   └── products.json
├── server.js            # Backend entry point (verify)
├── package.json
├── package-lock.json
├── .gitignore
└── docs/
    └── SOFTWARE_DESIGN.md
```

## 7. Functional Requirements

| ID | Requirement |
|---|---|
| FR-001 | Navigate between primary website sections. |
| FR-002 | Access organizational information. |
| FR-003 | View fundraising events. |
| FR-004 | Browse merchandise. |
| FR-005 | Select available merchandise options. |
| FR-006 | Add merchandise to a cart. |
| FR-007 | Review and modify cart contents. |
| FR-008 | Initiate merchandise checkout. |
| FR-009 | Initiate financial donations. |
| FR-010 | Process payments through Stripe. |
| FR-011 | Access prize donation information. |
| FR-012 | Maintain content through structured data sources. |
| FR-013 | Support distinct tax treatment for merchandise and donations. |
| FR-014 | Exclude past events from upcoming event listings. |

These requirements describe intended behaviour, not a certification that every requirement has passed acceptance testing.

## 8. Data Management

The application uses structured JSON files, including `events.json` and `products.json`, for organizational content. This provides human-readable data, minimal infrastructure requirements, straightforward JavaScript integration, and version-controlled updates.

JSON storage has limitations involving concurrent writes, transactional consistency, advanced querying, and administrative workflows. A future PostgreSQL, MySQL, or MongoDB integration could support persistent order records, inventory management, authentication, and browser-based content management.

## 9. Application Programming Interface

The backend provides HTTP-based communication between the frontend and application services. Principal operations include retrieving events, retrieving products, and initiating Stripe Checkout sessions.

Exact endpoint paths, request schemas, and response formats should be documented from the current source code. Endpoints should use appropriate HTTP status codes, consistent response structures, input validation, and meaningful errors. Transaction values must be validated server-side rather than trusted solely from the browser.

## 10. Payment Processing Architecture

Stripe Checkout delegates sensitive payment collection to a hosted payment environment, reducing the application's direct exposure to payment card information.

### 10.1 Checkout Workflow

1. The user selects merchandise or initiates a donation.
2. The frontend submits a checkout request to the backend.
3. The backend validates transaction information.
4. The backend requests a Stripe Checkout session.
5. The user is redirected to Stripe's hosted checkout page.
6. Stripe processes the transaction.
7. The user returns to the appropriate website page.
8. Transaction confirmation is verified through Stripe and, where configured, webhooks.

### 10.2 Merchandise and Donations

Merchandise and donations have distinct requirements for pricing, shipping, applicable taxes, descriptions, and reporting. Tax treatment must be confirmed by the organization.

### 10.3 Payment Confirmation

Production webhook handling should verify event signatures, prevent duplicate processing, and avoid treating browser redirects alone as proof of payment. Webhook configuration and live payment verification are acceptance requirements.

## 11. Security Considerations

Sensitive credentials are managed through environment variables. Local `.env` files must be excluded from version control, and production credentials must be configured through the hosting provider.

Security requirements include:

- Server-side request and price validation.
- HTTPS in production.
- Restricted API credential permissions.
- Secure credential rotation and storage.
- Stripe webhook signature verification where applicable.
- Dependency maintenance and vulnerability monitoring.
- Appropriate error handling without sensitive information in logs.

These are ongoing engineering requirements, not a certification of security compliance.

## 12. Deployment Architecture

The application is hosted on Render as a Node.js web service, with GitHub providing source code management and deployment integration.

### 12.1 Deployment Workflow

1. Develop and test changes locally.
2. Commit changes to Git.
3. Push changes to GitHub.
4. Deploy the configured branch through Render.
5. Install dependencies and start the application.
6. Verify production functionality.

Typical Node.js commands are:

```bash
npm install
npm start
```

Verify the actual build and start commands against `package.json` and Render settings.

### 12.2 Organizational Ownership

Production hosting and payment accounts are maintained under organizational ownership. The developer maintains source code through authorized repository access. This reduces dependence on an individual developer and establishes clear operational responsibilities.

## 13. Software Development Methodology

The project follows an iterative development approach involving requirements gathering, stakeholder communication, architectural planning, frontend and backend implementation, third-party integration, testing, deployment, issue resolution, and incremental maintenance.

## 14. Testing and Quality Assurance

Testing should cover functional behaviour, integration, responsiveness, regression, error handling, deployment, and user acceptance.

| Test ID | Scenario | Expected Result |
|---|---|---|
| TC-001 | Navigate between pages | Correct content appears. |
| TC-002 | Retrieve merchandise | Available products appear. |
| TC-003 | Add merchandise to cart | Contents and totals update. |
| TC-004 | Remove merchandise | Contents and totals update. |
| TC-005 | Initiate merchandise checkout | Valid Stripe session is created. |
| TC-006 | Initiate donation | Correct checkout session opens. |
| TC-007 | Cancel checkout | User can return and retry. |
| TC-008 | Submit invalid checkout data | Request is rejected appropriately. |
| TC-009 | View on mobile | Content remains accessible. |
| TC-010 | Encounter payment service error | Appropriate feedback appears. |
| TC-011 | Update event information | Updated content appears. |
| TC-012 | Complete live transaction | Payment confirmation is verified. |

These are representative test cases, not a completed test execution report.

## 15. Engineering Challenges and Solutions

### 15.1 Third-Party Payment Integration

Stripe integration introduces authentication, permissions, session creation, and configuration challenges. Centralizing payment operations in the backend and separating test and production credentials reduces complexity.

### 15.2 Development and Production Environments

Successful test-mode behaviour does not guarantee live-mode success. Environment variables, credential permissions, account settings, and deployment URLs require independent verification.

### 15.3 Shopping Cart and Browser State

External checkout redirects and browser navigation can affect application state. Cart behaviour, checkout button states, and retry workflows require regression testing.

### 15.4 Credential Protection

Environment variables, ignored configuration files, credential rotation, and repository push protection reduce the risk of exposing sensitive credentials.

### 15.5 Non-Technical Stakeholders

Structured data separates content from presentation. A future authenticated administration interface could allow organizational staff to update content independently.

## 16. Architectural Decision Records

| ID | Decision | Rationale | Trade-off |
|---|---|---|---|
| ADR-001 | Node.js, Express, vanilla JavaScript | Lightweight full-stack architecture | More complex interfaces may require additional structure. |
| ADR-002 | JSON-based content storage | Low cost and simple content updates | Limited concurrent updates and querying. |
| ADR-003 | Stripe Checkout | Delegate sensitive payment processing | External provider dependency. |
| ADR-004 | Render hosting | Reduce infrastructure administration | Provider pricing and service limitations. |
| ADR-005 | Client-owned production accounts | Organizational independence and continuity | Configuration changes require coordination. |

## 17. Risk Assessment

| Risk | Impact | Mitigation |
|---|---|---|
| Payment integration failure | Interrupted sales or donations | Production verification and integration testing |
| Credential exposure | Unauthorized access | Environment variables and restricted credentials |
| Hosting interruption | Website unavailability | Monitoring and recovery procedures |
| Free-tier hosting limitations | Slow initial responses | Evaluate paid hosting as needed |
| Incorrect product information | Pricing discrepancies | Data validation and controlled updates |
| Dependency vulnerabilities | Security exposure | Regular dependency reviews |
| Limited administrative features | Developer-dependent updates | Authenticated administration interface |
| Account access loss | Operational disruption | Documented ownership and recovery |
| External configuration changes | Integration failures | Configuration documentation and regression tests |

## 18. Maintenance and Operational Responsibilities

### Developer

- Maintain source code and technical documentation.
- Implement approved features and resolve defects.
- Review dependencies and security requirements.
- Support deployment troubleshooting and regression testing.

### Organization

- Maintain production account ownership and access.
- Manage Stripe financial and banking configuration.
- Approve pricing and organizational content.
- Determine applicable financial and tax requirements.

Changes affecting payments, pricing, taxes, or credentials require additional verification before deployment.

## 19. Future Development Roadmap

### Phase 1 — Production Stabilization

- Complete live payment acceptance testing.
- Verify donation and merchandise workflows, taxes, and shipping.
- Verify webhook configuration and transaction confirmation.
- Improve error reporting and regression testing.

### Phase 2 — Administrative Content Management

- Implement administrator authentication.
- Develop event and merchandise management interfaces.
- Support image and content updates.
- Reduce reliance on manual JSON modifications.

### Phase 3 — Persistent Data Management

- Evaluate and introduce a database when justified.
- Support persistent order records and inventory management.
- Establish backup and recovery procedures.

### Phase 4 — Application Enhancement

- Introduce automated tests, structured logging, and monitoring.
- Improve accessibility, SEO, and performance.
- Evaluate reporting, analytics, and additional fundraising functionality.

## 20. Current Project Status

The website has progressed through requirements gathering, design, implementation, integration, and cloud deployment. Ongoing development focuses on production payment verification, reliability, and maintainability.

Stripe test-mode functionality has previously been exercised. Live payment processing requires confirmation before the transaction workflows can be considered fully production-accepted. Update this section once the latest production status has been verified.

## 21. Software Engineering Competencies Demonstrated

- Full-stack web development and client-server architecture.
- Requirements analysis and stakeholder communication.
- HTTP API development and third-party integration.
- E-commerce and payment processing integration.
- Structured data and secure credential management.
- Cloud deployment and Git-based version control.
- Production troubleshooting and integration testing.
- Architectural decision-making and technical documentation.
- Software maintenance and client handover.

## 22. Conclusion

The Angie Woon Hope Society website demonstrates the practical application of software engineering principles to a real-world organizational problem. Its lightweight architecture balances functionality, maintainability, security, and operational cost while providing a foundation for future fundraising and community engagement capabilities.

Continued development will focus on operational reliability, administrative independence, and long-term scalability.

---

**Document author:** Adam Cole  
**Role:** Software Developer  
**Education:** Bachelor of Computer Science, Mount Royal University  
**Document version:** 1.0
