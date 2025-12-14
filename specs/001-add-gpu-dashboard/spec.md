# Feature Specification: GPU Dashboard (Streamlit)

**Feature Branch**: `001-add-gpu-dashboard`  
**Created**: 2025-12-14  
**Status**: Draft  
**Input**: User description: "Simple Python Streamlit app 'My AI Rig Monitor' that runs `nvidia-smi` via `subprocess`, shows raw output in a code block, refreshes every 5s, single-file `app.py`"

## User Scenarios & Testing *(mandatory)*

<!--
  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.
  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,
  you should still have a viable MVP (Minimum Viable Product) that delivers value.
  
  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.
  Think of each story as a standalone slice of functionality that can be:
  - Developed independently
  - Tested independently
  - Deployed independently
  - Demonstrated to users independently
-->

### User Story 1 - View GPU status (Priority: P1)

As a user running an AI rig, I want to open a simple web page that shows the current GPU status so I can quickly verify GPU health and usage.

**Why this priority**: This is the core user value — immediate visibility into GPU state.

**Independent Test**: Run `streamlit run app.py` on a machine with `nvidia-smi` available and verify the UI displays the title and raw `nvidia-smi` output and auto-refreshes.

**Acceptance Scenarios**:

1. **Given** Streamlit is running, **When** I open the app, **Then** I see the title "My AI Rig Monitor" and a code block containing the latest `nvidia-smi` output.
2. **Given** the app is open, **When** 5 seconds elapse, **Then** the code block updates with fresh `nvidia-smi` output without manual reload.

---

### User Story 2 - Handle missing or failing `nvidia-smi` (Priority: P2)

As a user, if `nvidia-smi` is not available or returns an error, I want the app to show a clear, friendly error message so I understand why live data is unavailable.

**Why this priority**: Prevents confusing blank UI and provides actionable feedback.

**Independent Test**: Run the app on a system without `nvidia-smi` (or temporarily rename it) and confirm the UI shows an explanatory error message instead of crashing.

**Acceptance Scenarios**:

1. **Given** `nvidia-smi` is not found, **When** the app attempts to fetch data, **Then** it shows a descriptive error message like "`nvidia-smi` not found or failed to run".

---

### User Story 3 - Single-file delivery (Priority: P3)

As a developer or operator, I want the entire app contained in a single `app.py` file so it is easy to run, inspect, and deploy.

**Why this priority**: Keeps the MVP minimal and easy to review.

**Independent Test**: Verify only `app.py` is required to run the app and that `streamlit run app.py` starts the UI as described.

**Acceptance Scenarios**:

1. **Given** the repository, **When** I list files, **Then** `app.py` exists at the repository root containing all app logic and no other application code files are required.

---

[Add more user stories as needed, each with an assigned priority]

### Edge Cases

- `nvidia-smi` intermittently fails (transient error): app should continue to retry on the next refresh and display the most recent successful output or an error message.
- Multiple GPUs: `nvidia-smi` typically returns combined output; the app should display raw output as-is (no parsing required in MVP).
- Permission issues: if `nvidia-smi` requires elevated privileges, display a clear error message indicating the permission problem.
- Very long output: ensure the UI scrolls or truncates sensibly (the code block can scroll) so the page remains usable.

## Requirements *(mandatory)*

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right functional requirements.
-->

### Functional Requirements

- **FR-001**: The app MUST display the page title "My AI Rig Monitor" on load.
- **FR-002**: The app MUST run `nvidia-smi` using Python's `subprocess` module and capture its standard output.
- **FR-003**: The app MUST display the raw `nvidia-smi` output in a visible, monospaced code block.
- **FR-004**: The app MUST automatically refresh the `nvidia-smi` output at a 5-second interval (approximate; within 1s tolerance acceptable).
- **FR-005**: The entire application MUST be contained in a single file named `app.py` located at the repository root.
- **FR-006**: The app MUST display a clear, user-facing error message if `nvidia-smi` is not present or fails to run.

**Assumptions**:

- The runtime environment has Python and Streamlit installed and `nvidia-smi` is available on PATH for systems with NVIDIA GPUs.
- This feature targets a local/operational monitoring workflow (no authentication, remote access, or persistence required for MVP).

**Constraints (user-specified)**:

- The user requested the app use the Streamlit library and Python's `subprocess` to run `nvidia-smi`. These are explicit choices from the feature request and should remain documented.

### Key Entities

- **GPU Output (string)**: Raw textual output produced by `nvidia-smi`, treated as read-only display data.
- **App UI (title + code block)**: The rendered Streamlit components that present the GPU Output and any error messages.

## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: On launch, the page displays the title "My AI Rig Monitor" and a code block with `nvidia-smi` output (verifiable within 10 seconds of app start).
- **SC-002**: The displayed `nvidia-smi` output updates automatically at least once every 5 seconds while the app is open (tolerance ±1s).
- **SC-003**: `app.py` can be launched locally and results in the expected UI without requiring additional files.
- **SC-004**: If `nvidia-smi` is missing or fails, the UI shows a clear error message and remains responsive.
