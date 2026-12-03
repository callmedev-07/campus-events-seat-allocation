# Team split and GitHub history

Group 8 · CampusEvents — Fair Seat Allocation · Repository: https://github.com/callmedev-07/campus-events-seat-allocation

## Who owns what

Each person owns two modules and their check file, contributed documentation, and made **4 commits**.

| Person | GitHub | Code | Checks | Docs |
|---|---|---|---|---|
| **Devarshi Raj Parasar** | callmedev-07 | `models.py`, `seat_manager.py` | `tests/check_models.py` | `README.md`, `.gitignore` |
| **Soham Senapati** | sohammsenapati-blr | `data_structures.py`, `sorting.py` | `tests/check_structures.py` | `docs/PSEUDOCODE.md`, `docs/flowcharts/` |
| **Rajarshi Chakraborty** | rajarshich07-gif | `validation.py`, `sample_data.py` | `tests/check_validation.py` | `docs/DOCUMENTATION.md` |
| **Aayush Makwana** | aayushmakwana-007 | `allocators.py`, `main.py` | `tests/check_allocators.py` | `docs/TEAM_AND_GITHUB.md` (final version) |
| **Shivansh Gupta** | ShivG2009 | `optimal.py`, `reports.py` | `tests/check_optimal.py` | `docs/sample_output/`, `docs/TEAM_AND_GITHUB.md` (first version) |

## The 20 commits

Every commit was one upload on the GitHub website, made by the person named, from their own account. Code went first, then the check files, then the docs.

| # | Who | Files | Commit message |
|---|---|---|---|
| 1 | Devarshi Raj Parasar | `.gitignore` | `Add .gitignore` |
| 2 | Devarshi Raj Parasar | `models.py` | `Add request and event models with scoring rules` |
| 3 | Devarshi Raj Parasar | `README.md` | `Add README` |
| 4 | Devarshi Raj Parasar | `seat_manager.py`, `tests/__init__.py`, `tests/check_models.py` | `Add seat manager and its checks` |
| 5 | Soham Senapati | `data_structures.py` | `Add waitlist queue and undo stack` |
| 6 | Soham Senapati | `sorting.py` | `Add quick sort, ranking order and shuffle` |
| 7 | Soham Senapati | `tests/check_structures.py` | `Add checks for data structures and sorting` |
| 8 | Soham Senapati | `docs/PSEUDOCODE.md`, `docs/flowcharts/…` | `Add pseudocode and flowcharts` |
| 9 | Rajarshi Chakraborty | `validation.py` | `Add request validation and duplicate handling` |
| 10 | Rajarshi Chakraborty | `sample_data.py` | `Add sample events, edge cases and data generator` |
| 11 | Rajarshi Chakraborty | `tests/check_validation.py` | `Add checks for validation and sample data` |
| 12 | Rajarshi Chakraborty | `docs/DOCUMENTATION.md` | `Add project documentation` |
| 13 | Aayush Makwana | `allocators.py` | `Add greedy, FCFS and lottery allocators` |
| 14 | Aayush Makwana | `tests/check_allocators.py` | `Add checks for allocators` |
| 15 | Aayush Makwana | `main.py` | `Add menu and program flow` |
| 16 | Shivansh Gupta | `optimal.py` | `Add DP optimum and brute-force check` |
| 17 | Shivansh Gupta | `reports.py` | `Add reports, method comparison and speed test` |
| 18 | Shivansh Gupta | `tests/check_optimal.py` | `Add checks for DP and reports` |
| 19 | Shivansh Gupta | `docs/sample_output/…`, `docs/TEAM_AND_GITHUB.md` | `Add sample outputs and team plan` |
| 20 | Aayush Makwana | `docs/TEAM_AND_GITHUB.md` | `Update team plan` |

Count: Devarshi 4 · Soham 4 · Rajarshi 4 · Aayush 4 · Shivansh 4.

The slide deck is not in the repository; it is presented separately.

## Presentation running order (10 minutes)

| Time | Who | Slides | Highlight |
|---|---|---|---|
| 0:00–1:45 | Devarshi Raj Parasar | 1–4: Cover, Problem, Assumptions, Priority rule | the worked example (Rohan Saxena scores 10 + 50 + 15 + 25 = 100) |
| 1:45–3:30 | Soham Senapati | 5–8: Decomposition, Flowchart, Pseudocode, Data structures | why the waitlist has a tail pointer and why undo is a stack |
| 3:30–5:00 | Rajarshi Chakraborty | 9–10: Validation, Edge cases | **live:** `python main.py` → option 4, scroll to edge cases 3 and 6 |
| 5:00–7:30 | Aayush Makwana | 11–13: Four methods, Why greedy, Live demo | **live:** option 1 (workshop), then option 3 (fest + cancellations) |
| 7:30–10:00 | Shivansh Gupta | 14–17: Results, Speed, AI usage, Close | **live, if time:** option 5 → Fest |

## Running it

```
python main.py
python -m tests.check_models
python -m tests.check_structures
python -m tests.check_validation
python -m tests.check_allocators
python -m tests.check_optimal
```
