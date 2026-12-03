# Team split and GitHub plan

Group 8 · CampusEvents — Fair Seat Allocation · Repository: https://github.com/callmedev-07/campus-events-seat-allocation (private)

## Who owns what

Everyone owns two modules, one check file and one documentation piece, and makes **exactly 4 commits**.

| Person | Code | Checks | Docs |
|---|---|---|---|
| **Devarshi Raj Parasar** | `models.py`, `seat_manager.py` | `tests/check_models.py` | `README.md`, `.gitignore` |
| **Soham Senapati** | `data_structures.py`, `sorting.py` | `tests/check_structures.py` | `docs/PSEUDOCODE.md`, `docs/flowcharts/` |
| **Rajarshi Chakraborty** | `validation.py`, `sample_data.py` | `tests/check_validation.py` | `docs/DOCUMENTATION.md` |
| **Aayush Makwana** | `allocators.py`, `main.py` | `tests/check_allocators.py` | `docs/slides/` (deck as PDF) |
| **Shivansh Gupta** | `optimal.py`, `reports.py` | `tests/check_optimal.py` | `docs/sample_output/`, this file |

## The 20 commits, in order

Every commit is one upload on the GitHub website, so one upload is exactly one commit. Each person uploads from their own laptop, signed in to their own GitHub account. The program runs in full once all 20 are in.

| Step | Who | Files | Commit message |
|---|---|---|---|
| 1 ✔ done | Devarshi Raj Parasar | `.gitignore` | `Add .gitignore` |
| 2 ✔ done | Devarshi Raj Parasar | `models.py` | `Add request and event models with scoring rules` |
| 3 ✔ done | Devarshi Raj Parasar | `README.md` | `Add README` |
| 4 ✔ done | Devarshi Raj Parasar | `seat_manager.py`, `tests/__init__.py`, `tests/check_models.py` | `Add seat manager and its checks` |
| 5 | Soham Senapati | `data_structures.py` | `Add waitlist queue and undo stack` |
| 6 | Soham Senapati | `sorting.py` | `Add quick sort, ranking order and shuffle` |
| 7 | Soham Senapati | `tests/check_structures.py` | `Add checks for data structures and sorting` |
| 8 | Soham Senapati | `docs/PSEUDOCODE.md`, `docs/flowcharts/…` (every file in the folder) | `Add pseudocode and flowcharts` |
| 9 | Rajarshi Chakraborty | `validation.py` | `Add request validation and duplicate handling` |
| 10 | Rajarshi Chakraborty | `sample_data.py` | `Add sample events, edge cases and data generator` |
| 11 | Rajarshi Chakraborty | `tests/check_validation.py` | `Add checks for validation and sample data` |
| 12 | Rajarshi Chakraborty | `docs/DOCUMENTATION.md` | `Add project documentation` |
| 13 | Aayush Makwana | `allocators.py` | `Add greedy, FCFS and lottery allocators` |
| 14 | Aayush Makwana | `tests/check_allocators.py` | `Add checks for allocators` |
| 15 | Aayush Makwana | `main.py` | `Add menu and program flow` |
| 16 | Aayush Makwana | `docs/slides/CampusEvents-Group8.pdf` | `Add presentation slides` |
| 17 | Shivansh Gupta | `optimal.py` | `Add DP optimum and brute-force check` |
| 18 | Shivansh Gupta | `reports.py` | `Add reports, method comparison and speed test` |
| 19 | Shivansh Gupta | `tests/check_optimal.py` | `Add checks for DP and reports` |
| 20 | Shivansh Gupta | `docs/sample_output/…` (every file in the folder), `docs/TEAM_AND_GITHUB.md` | `Add sample outputs and team plan` |

Count: Devarshi 1–4 (done) · Soham 5–8 · Rajarshi 9–12 · Aayush 13–16 · Shivansh 17–20. That is 4 each.

**Order:** Soham → Rajarshi → Aayush → Shivansh is the tidy order, but nobody touches anyone else’s files, so uploading at the same time is fine too. Do your own 4 steps in order.

**The one rule that keeps the count equal:** never make a commit that isn’t on this list. That means no fixing typos on GitHub, no “Add file → Create new file”, and no deleting files. If something goes wrong, message Devarshi before touching anything.

## Presentation running order (10 minutes)

| Time | Who | Slides | Highlight |
|---|---|---|---|
| 0:00–1:45 | Devarshi Raj Parasar | 1–4: Cover, Problem, Assumptions, Priority rule | the worked example (Rohan Saxena scores 10 + 50 + 15 + 25 = 100) |
| 1:45–3:30 | Soham Senapati | 5–8: Decomposition, Flowchart, Pseudocode, Data structures | why the waitlist has a tail pointer and why undo is a stack |
| 3:30–5:00 | Rajarshi Chakraborty | 9–10: Validation, Edge cases | **live:** `python main.py` → option 4, scroll to edge cases 3 and 6 |
| 5:00–7:30 | Aayush Makwana | 11–13: Four methods, Why greedy, Live demo | **live:** option 1 (workshop), then option 3 (fest + cancellations) |
| 7:30–10:00 | Shivansh Gupta | 14–17: Results, Speed, AI usage, Close | **live, if time:** option 5 → Fest |
