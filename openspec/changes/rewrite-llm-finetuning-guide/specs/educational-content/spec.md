# Specification: Educational Content System

## ADDED Requirements

### Requirement: Progressive Learning Pathway
The system SHALL provide a structured 6-stage learning pathway from foundational knowledge to expert-level mastery of LLM fine-tuning techniques.

#### Scenario: Beginner starts learning journey
- **GIVEN** a user with no prior LLM fine-tuning experience
- **WHEN** they access the index page
- **THEN** the system displays a visual roadmap showing all 6 stages
- **AND** provides a prerequisite skill checker to assess readiness
- **AND** recommends starting at Stage 0 (Foundations)

#### Scenario: Advanced user skips to relevant stage
- **GIVEN** a user with existing ML/PyTorch knowledge
- **WHEN** they complete the prerequisite checker
- **AND** indicate proficiency in Python, ML, and Transformers
- **THEN** the system recommends starting at Stage 2 (Practice) or Stage 3 (Advanced)
- **AND** provides quick-access links to skip earlier stages

#### Scenario: User tracks progress across stages
- **GIVEN** a user has completed Stage 1
- **WHEN** they navigate to the index page
- **THEN** Stage 1 is visually marked as completed (checkmark, color change)
- **AND** Stage 2 is highlighted as the next recommended step
- **AND** progress percentage is displayed (e.g., "1/6 stages completed")

---

### Requirement: Multi-Layer Code Examples
The system SHALL present code examples in three progressive layers: Core Logic, Functional Implementation, and Production-Ready, allowing learners to understand concepts at increasing depths.

#### Scenario: User views Layer 1 (Core Logic)
- **GIVEN** a code example with 3 layers
- **WHEN** the user first loads the page
- **THEN** Layer 1 (Core Logic) is displayed by default
- **AND** the code contains 5-10 lines showing only essential logic
- **AND** complexity like error handling, type hints, and optimizations is omitted

#### Scenario: User switches to Layer 2 (Functional)
- **GIVEN** a 3-layer code example
- **WHEN** the user clicks the "Layer 2: Functional" tab
- **THEN** the display switches to show 50-100 lines of complete working code
- **AND** includes function signatures, docstrings, and basic error handling
- **AND** the user preference for Layer 2 is saved in localStorage

#### Scenario: User views Layer 3 (Production)
- **GIVEN** a 3-layer code example
- **WHEN** the user clicks the "Layer 3: Production" tab
- **THEN** the display shows 200+ lines of production-ready code
- **AND** includes comprehensive error handling, logging, type annotations
- **AND** includes performance optimizations and unit tests

#### Scenario: User copies code to clipboard
- **GIVEN** a code example with visible Layer 2
- **WHEN** the user clicks the copy button
- **THEN** the active layer's code is copied to the clipboard
- **AND** a toast notification confirms "Code copied!"
- **AND** the notification disappears after 2 seconds

---

### Requirement: Interactive SVG Diagrams
The system SHALL use SVG-based diagrams to visualize complex concepts such as attention mechanisms, model architectures, and training workflows.

#### Scenario: User views a flowchart diagram
- **GIVEN** a flowchart showing the fine-tuning decision tree
- **WHEN** the diagram is rendered
- **THEN** nodes are visually distinct (circles for processes, diamonds for decisions)
- **AND** connecting arrows have directional markers
- **AND** color coding differentiates paths (e.g., LoRA path in blue, Full FT in orange)

#### Scenario: User hovers over diagram node
- **GIVEN** an interactive architecture diagram
- **WHEN** the user hovers over a node (e.g., "LoRA Layer")
- **THEN** the node is highlighted with a glow effect
- **AND** a tooltip appears showing detailed information
- **AND** connected nodes are subtly highlighted to show relationships

#### Scenario: Diagram is accessible to screen readers
- **GIVEN** any SVG diagram in the content
- **WHEN** a screen reader encounters the diagram
- **THEN** the `<svg>` element has `role="img"` and `aria-labelledby` attributes
- **AND** a `<title>` element provides a concise description
- **AND** a `<desc>` element provides detailed context if needed

---

### Requirement: Checkpoint Quizzes
The system SHALL embed quizzes at the end of each stage to validate comprehension before progression.

#### Scenario: User answers quiz question
- **GIVEN** a stage with 10 checkpoint questions
- **WHEN** the user clicks on a question
- **THEN** the question expands to reveal answer options (multiple choice)
- **AND** the user can select one answer
- **WHEN** the user clicks "Show Answer"
- **THEN** the correct answer is highlighted in green
- **AND** incorrect answers are grayed out
- **AND** an explanation for the correct answer is displayed

#### Scenario: User completes all quiz questions
- **GIVEN** a quiz with 10 questions
- **WHEN** the user has answered all 10 questions
- **THEN** a completion summary is displayed (e.g., "10/10 answered")
- **AND** a "Continue to Next Stage" button is enabled
- **AND** the quiz completion status is saved in localStorage

#### Scenario: User retries quiz
- **GIVEN** a completed quiz
- **WHEN** the user clicks "Reset Quiz"
- **THEN** all answers are collapsed back to question-only view
- **AND** the user can answer questions again
- **AND** the completion counter resets to 0/10

---

### Requirement: Hardware Compatibility Guidance
The system SHALL provide tools to help users determine if their hardware is sufficient for different fine-tuning methods.

#### Scenario: User checks GPU memory requirements
- **GIVEN** a user with a 16GB VRAM GPU
- **WHEN** they access the hardware compatibility calculator
- **AND** select "LLaMA-7B" as the model
- **THEN** the system displays memory requirements for different methods:
  - Full Fine-Tuning: 28GB (Not compatible ❌)
  - LoRA: 12GB (Compatible ✅)
  - QLoRA: 6GB (Compatible ✅)
- **AND** recommends QLoRA as the optimal method for their hardware

#### Scenario: User explores cloud GPU options
- **GIVEN** a user without a local GPU
- **WHEN** they view the hardware guide
- **THEN** the system lists free cloud options (Google Colab, Kaggle, Paperspace)
- **AND** provides pricing for paid cloud services (AWS, GCP, Lambda Labs)
- **AND** links to setup tutorials for each platform

---

### Requirement: Responsive Design
The system SHALL adapt its layout and content presentation for mobile, tablet, and desktop screen sizes.

#### Scenario: User views content on mobile
- **GIVEN** a viewport width of 375px (iPhone SE)
- **WHEN** any stage page loads
- **THEN** the layout switches to a single-column grid
- **AND** diagrams scale proportionally to fit the screen
- **AND** code blocks allow horizontal scrolling if content exceeds width
- **AND** navigation menu collapses to a hamburger icon

#### Scenario: User views content on desktop
- **GIVEN** a viewport width of 1440px
- **WHEN** any stage page loads
- **THEN** the layout uses a 3-column grid where appropriate (e.g., comparison tables)
- **AND** side-by-side diagrams are displayed for comparisons
- **AND** the navigation menu is persistently visible

#### Scenario: User resizes browser window
- **GIVEN** a stage page loaded on desktop
- **WHEN** the user resizes the window from 1440px to 768px
- **THEN** the layout transitions smoothly from 3-column to 2-column
- **AND** no content is clipped or inaccessible
- **AND** transitions complete within 300ms

---

### Requirement: Accessibility Compliance
The system SHALL meet WCAG 2.1 Level AA accessibility standards to ensure usability for people with disabilities.

#### Scenario: User navigates with keyboard only
- **GIVEN** a user without a mouse
- **WHEN** they use Tab key to navigate
- **THEN** all interactive elements (links, buttons, code tabs) receive focus
- **AND** focused elements have a visible focus indicator (3px blue outline)
- **AND** Enter/Space keys activate focused elements
- **AND** Escape key closes modals or expanded sections

#### Scenario: Screen reader announces diagram
- **GIVEN** a user with a screen reader (NVDA/JAWS)
- **WHEN** they encounter an SVG diagram
- **THEN** the screen reader announces the diagram title
- **AND** reads the description providing context
- **AND** does not read individual SVG path/rect elements

#### Scenario: Color contrast meets standards
- **GIVEN** any text on the page
- **WHEN** contrast is measured
- **THEN** normal text (< 18pt) has a contrast ratio ≥ 4.5:1
- **AND** large text (≥ 18pt) has a contrast ratio ≥ 3:1
- **AND** interactive elements have ≥ 3:1 contrast with adjacent colors

#### Scenario: User enables reduced motion
- **GIVEN** a user with motion sensitivity
- **WHEN** they enable "prefers-reduced-motion" in their OS
- **THEN** all animations are disabled or replaced with simple fades
- **AND** scroll-triggered animations are removed
- **AND** essential information remains visible without animation

---

### Requirement: Performance Optimization
The system SHALL load quickly and respond smoothly even on slower connections and devices.

#### Scenario: Page loads on 3G connection
- **GIVEN** a simulated 3G connection (750kbps, 100ms RTT)
- **WHEN** a stage page is loaded
- **THEN** First Contentful Paint (FCP) occurs within 1.5 seconds
- **AND** Time to Interactive (TTI) occurs within 3.5 seconds
- **AND** total page size is under 500KB (including images, CSS, JS)

#### Scenario: Lighthouse performance audit
- **GIVEN** any stage page
- **WHEN** a Lighthouse audit is run
- **THEN** the Performance score is ≥ 90
- **AND** the Accessibility score is ≥ 90
- **AND** the Best Practices score is ≥ 90
- **AND** no critical issues are flagged

#### Scenario: User scrolls through long page
- **GIVEN** a stage page with 50+ sections
- **WHEN** the user scrolls rapidly
- **THEN** scrolling remains smooth at 60fps
- **AND** no layout shifts occur during scroll
- **AND** images/diagrams below the fold load progressively (lazy loading)

---

### Requirement: Content Reusability
The system SHALL use a shared component library to ensure visual consistency and ease of maintenance across all 6 stages.

#### Scenario: Developer adds a new callout box
- **GIVEN** a developer editing Stage 3
- **WHEN** they want to add a warning callout
- **THEN** they use the `.callout.callout--warning` CSS class
- **AND** the callout renders with the standard orange color and warning icon
- **AND** no custom CSS is needed

#### Scenario: Design system is updated
- **GIVEN** a change to the primary accent color in `shared/variables.css`
- **WHEN** the CSS file is updated from `#22d3ee` to `#38bdf8`
- **THEN** all stages automatically reflect the new color
- **AND** no individual stage files need modification
- **AND** the change is consistent across all interactive elements

---

### Requirement: Offline Functionality
The system SHALL function fully offline once pages are cached by the browser.

#### Scenario: User loads pages while online
- **GIVEN** a user with an internet connection
- **WHEN** they visit the index page and navigate to Stage 1
- **THEN** all assets (HTML, CSS, JS, SVGs) are cached by the browser

#### Scenario: User accesses content offline
- **GIVEN** a user who has previously visited the site while online
- **WHEN** they lose internet connection
- **AND** navigate to any previously visited page
- **THEN** the page loads from browser cache
- **AND** all interactive features work (code tabs, quizzes, diagrams)
- **AND** only external resources (e.g., Google Fonts CDN) may fail gracefully

---

### Requirement: Search Engine Optimization
The system SHALL be optimized for discoverability via search engines.

#### Scenario: Search engine indexes page
- **GIVEN** a stage page with content
- **WHEN** a search engine crawler visits
- **THEN** the page has a descriptive `<title>` tag (e.g., "Stage 1: Essentials - LLM Fine-Tuning Guide")
- **AND** includes a `<meta name="description">` with a 150-character summary
- **AND** uses semantic HTML headings (H1 for page title, H2 for major sections)

#### Scenario: Page is shared on social media
- **GIVEN** a user sharing a stage page on Twitter/Facebook
- **WHEN** the URL is posted
- **THEN** Open Graph meta tags populate the preview:
  - `og:title`, `og:description`, `og:image`, `og:url`
- **AND** Twitter Card meta tags are present for enhanced previews

---

### Requirement: Update Mechanism
The system SHALL clearly indicate when content was last updated and provide a changelog.

#### Scenario: User checks content freshness
- **GIVEN** a stage page
- **WHEN** the user views the page header
- **THEN** a "Last Updated: YYYY-MM-DD" badge is prominently displayed
- **AND** clicking the badge shows a changelog of recent updates

#### Scenario: Major update is released
- **GIVEN** a new PEFT method (e.g., DoRA) is added to Stage 3
- **WHEN** the content is updated
- **THEN** the changelog lists: "2024-10-20: Added DoRA technique section"
- **AND** the "Last Updated" date is changed to reflect the update
- **AND** users who previously completed Stage 3 see a "New Content Available" notification (via localStorage check)

---

## MODIFIED Requirements
(None - this is a new capability)

---

## REMOVED Requirements
(None - this is a new capability)
