---

# Tasks: GPU Dashboard (Streamlit)

**Input**: Design documents: [plan.md](plan.md), [spec.md](spec.md)

## Phase 1: Setup (Shared Infrastructure)

- [ ] T001 Create `plan.md` in specs/001-add-gpu-dashboard/ (already created) [specs/001-add-gpu-dashboard/plan.md]
- [ ] T002 [P] Create `tasks.md` in specs/001-add-gpu-dashboard/ (this file) [specs/001-add-gpu-dashboard/tasks.md]
- [x] T003 [P] Add `requirements.txt` with `streamlit` in repository root [requirements.txt]
- [x] T004 [P] Add or update `README.md` with install and run instructions (`pip install -r requirements.txt` and `streamlit run app.py`) [README.md]

---

## Phase 2: Foundational (Blocking Prerequisites)

- [ ] T005 [P] Add a minimal smoke test script `scripts/smoke/test_imports.sh` that verifies `python -c "import streamlit"` [scripts/smoke/test_imports.sh]
- [ ] T006 [P] Ensure licensing/CI notes (if the repo has CI) include `pip install -r requirements.txt` step (update `.github/workflows` or README as needed) [.github/workflows/* or README.md]

**Checkpoint**: Once `requirements.txt` and README are in place, user story work can begin.

---

## Phase 3: User Story 1 - View GPU status (Priority: P1) 🎯 MVP

**Goal**: Display the title and raw `nvidia-smi` output in a code block and auto-refresh every 5s (single-file `app.py`).

**Independent Test**: `streamlit run app.py` shows the title "My AI Rig Monitor" and a code block with `nvidia-smi` output that updates at ~5s intervals.

- [x] T007 [US1] Create `app.py` skeleton with Streamlit page title "My AI Rig Monitor" and a main render function [app.py]
- [x] T008 [US1] Implement `nvidia-smi` call using `subprocess.run(['nvidia-smi'], capture_output=True, text=True, check=False)` and capture stdout/stderr in `app.py` [app.py]
- [x] T009 [US1] Display the captured stdout in a monospaced code block using Streamlit (e.g., `st.code(...)`) in `app.py` [app.py]
- [x] T010 [US1] Implement auto-refresh of the displayed output approximately every 5 seconds in `app.py` (use Streamlit-friendly pattern such as `st_autorefresh` or an equivalent) [app.py]
- [x] T011 [US1] Add basic UI layout/spacing so the code block is scrollable if output is long [app.py]

**Checkpoint**: US1 should be demonstrable with `streamlit run app.py`.

---

## Phase 4: User Story 2 - Handle missing or failing `nvidia-smi` (Priority: P2)

**Goal**: Show a clear, friendly error message when `nvidia-smi` is missing or fails.

**Independent Test**: Run the app without `nvidia-smi` in PATH and confirm the UI presents a descriptive error rather than crashing.

- [ ] T012 [US2] Detect when `nvidia-smi` is not found or returns a non-zero exit code and display a clear error message in the UI [app.py]
- [ ] T013 [US2] If `nvidia-smi` intermittently fails, preserve the last successful output (if any) and show transient error messaging until next refresh [app.py]

**Checkpoint**: US2 is complete when errors are shown gracefully and the app remains responsive.

---

## Phase 5: User Story 3 - Single-file delivery (Priority: P3)

**Goal**: Keep all app logic in `app.py` and ensure the app is easy to run and inspect.

**Independent Test**: `ls` at repo root shows `app.py` as the only app file and `streamlit run app.py` works.

- [ ] T014 [US3] Ensure all logic and helper functions reside in `app.py` and remove any additional app code files (if any were created) [app.py]
- [ ] T015 [US3] Add a usage docstring and run instructions at top of `app.py` (also reference `README.md`) [app.py]

---

## Phase N: Polish & Cross-Cutting Concerns

- [ ] T016 [P] Update `[specs/001-add-gpu-dashboard/checklists/requirements.md]` to mark implementation tasks as complete and document manual verification steps [specs/001-add-gpu-dashboard/checklists/requirements.md]
- [ ] T017 [P] Add a minimal smoke test that runs `streamlit run app.py` in the background and ensures the process starts (optional) [scripts/smoke/test_run_app.sh]
- [ ] T018 Commit changes, push branch `001-add-gpu-dashboard`, and create a PR summarizing work [git]

---

## Dependencies & Execution Order

- Phase 1 (Setup) → Phase 2 (Foundational) → Phase 3+ (User Stories)
- US1 (P1) should be implemented first as the MVP slice. US2 and US3 can be implemented in parallel after foundational tasks are ready.

## Parallel Opportunities

- `requirements.txt` (`T003`) and `README.md` (`T004`) can be worked on in parallel (both are [P]).
- Smoke tests (`T005`) and CI notes (`T006`) are parallelizable.
- Once foundational work is done, US1, US2, and US3 tasks can be worked on by different developers in parallel.

## Implementation Strategy

- MVP: Complete Setup + Foundational, then implement US1 fully and verify (stop to validate). After US1 is verified, implement US2 and US3.
- Keep tasks small and atomic so each can be completed and tested independently.

---

**Files referenced**: `app.py`, `requirements.txt`, `README.md`, `specs/001-add-gpu-dashboard/tasks.md`, `specs/001-add-gpu-dashboard/checklists/requirements.md`
