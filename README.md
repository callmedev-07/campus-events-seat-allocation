# CampusEvents — Fair Seat Allocation

Group 8 · Algorithmic Thinking and Programming · Track 6

Devarshi Raj Parasar · Soham Senapati · Rajarshi Chakraborty · Aayush Makwana · Shivansh Gupta

A command-line Python program that decides who gets a seat when more students want to attend a campus event than there are seats. It ranks every request by a transparent priority score, fills seats greedily without ever letting a lower-ranked request jump the queue, and keeps a live waitlist that moves up automatically when someone cancels.

```
python main.py
```

No external packages. Python 3.8+.

## What it does

- **Three event types, three rules.** Workshops favour relevant departments; guest lectures add a final-year bonus and keep 25% of seats open to other departments; fests ignore department and year entirely.
- **Fair ranking.** score = base + relevance + year + fairness (missed out last time: +25; no-shows: −15 each, capped). Ties go to the earlier registration.
- **Greedy allocation** with group requests (all-or-nothing). A request that doesn't fit is skipped, not a stopping point.
- **Validation** of every entry, with a reason for each rejection. Duplicate requests keep the earliest one.
- **Cancellations** promote from the waitlist automatically; **undo** reverses the last action.
- **Comparison** against first-come-first-served, a random lottery and the true optimum (DP knapsack), plus a **speed test** and a **brute-force check** of the DP.

## Files

| File | What it holds | Owner |
|---|---|---|
| `models.py` | `SeatRequest`, `Event`, `Workshop`, `GuestLecture`, `Fest`, scoring rules | Devarshi Raj Parasar |
| `seat_manager.py` | `AllocationResult`: allocate, waitlist, cancel, promote, undo | Devarshi Raj Parasar |
| `tests/check_models.py` | 33 checks | Devarshi Raj Parasar |
| `data_structures.py` | `Waitlist` queue and `ActionHistory` stack (linked lists) | Soham Senapati |
| `sorting.py` | Quick sort with random pivot, ranking order, shuffle | Soham Senapati |
| `tests/check_structures.py` | 32 checks | Soham Senapati |
| `validation.py` | Request and event validation, duplicate removal, safe input | Rajarshi Chakraborty |
| `sample_data.py` | 3 normal cases, 7 edge cases, random generator | Rajarshi Chakraborty |
| `tests/check_validation.py` | 36 checks | Rajarshi Chakraborty |
| `allocators.py` | `Allocator` base, Greedy, FCFS, Lottery, `run_allocation` | Aayush Makwana |
| `main.py` | Menu and program flow | Aayush Makwana |
| `tests/check_allocators.py` | 19 checks | Aayush Makwana |
| `optimal.py` | DP knapsack optimum, brute force | Shivansh Gupta |
| `reports.py` | Tables, fairness metrics, comparison, speed test | Shivansh Gupta |
| `tests/check_optimal.py` | 15 checks | Shivansh Gupta |

Docs: [`docs/DOCUMENTATION.md`](docs/DOCUMENTATION.md) · [`docs/PSEUDOCODE.md`](docs/PSEUDOCODE.md) · [`docs/flowcharts/`](docs/flowcharts/) · [`docs/sample_output/`](docs/sample_output/) · [`docs/TEAM_AND_GITHUB.md`](docs/TEAM_AND_GITHUB.md)

## Run the checks

From the project folder (on a Mac, `python3` instead of `python`):

```
python -m tests.check_models
python -m tests.check_structures
python -m tests.check_validation
python -m tests.check_allocators
python -m tests.check_optimal
```

135 checks in total, all passing.

## Headline results

| Event | Greedy vs optimum | Queue-jumps: greedy / FCFS / DP |
|---|---|---|
| Workshop (20 seats, 28 requests) | 100% | 0 / 62 / 0 |
| Guest lecture (30 seats, 30 requests) | 99.1% (open quota on purpose) | 4 / 78 / 0 |
| Fest (24 seats, 14 group requests) | 100%, and 8 groups served vs DP's 5 | 0 / 8 / 3 |

At 2,000 requests, greedy runs in a few milliseconds; the DP needs about half a second.

## How it works

```mermaid
flowchart LR
    A[Raw requests] --> B[Validate + remove duplicates]
    B --> C[Score each request]
    C --> D[Quick sort by score, time, ID]
    D --> E[Phase 1: open quota]
    E --> F[Phase 2: greedy fill]
    F --> G[Allocated]
    F --> H[Waitlist queue]
    B --> I[Rejected + reason]
    G -. cancel .-> J[Promote from waitlist]
    H -. cancel .-> J
    J -. undo stack .-> K[Undo]
```
