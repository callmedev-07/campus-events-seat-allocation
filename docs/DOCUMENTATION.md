# CampusEvents — Fair Seat Allocation

**Algorithmic Thinking and Programming — Group Project, Track 6**
Group 8 · IIM Bangalore UG Programme

Devarshi Raj Parasar · Soham Senapati · Rajarshi Chakraborty · Aayush Makwana · Shivansh Gupta

---

## Contents

1. [Problem statement](#1-problem-statement)
2. [Assumptions and simplifications](#2-assumptions-and-simplifications)
3. [The priority rule](#3-the-priority-rule)
4. [Decomposition](#4-decomposition)
5. [Choice of algorithm and justification](#5-choice-of-algorithm-and-justification)
6. [Data structures and why each one](#6-data-structures-and-why-each-one)
7. [Edge cases](#7-edge-cases)
8. [Testing](#8-testing)
9. [Results](#9-results)
10. [How to run](#10-how-to-run)
11. [Course concepts used](#11-course-concepts-used)
12. [Limitations and what we would do next](#12-limitations-and-what-we-would-do-next)
13. [AI usage](#13-ai-usage)

---

## 1. Problem statement

CampusEvents runs workshops, guest lectures and fests. Each has a fixed number of seats, and popular ones get far more requests than seats. Someone has to decide who gets in.

The easy answers are both unfair in their own way. First come, first served rewards whoever has the fastest internet connection and the free-est 9 a.m. A pure lottery ignores the fact that a Data Science student has a real reason to be in a hands-on Python workshop that a curious Design student does not. CampusEvents wants something in between: a system that gives seats to the strongest claims first, treats ties predictably, gives people who lost out last time a better chance this time, and can explain every decision.

Our system takes an event and a list of seat requests, and produces:

- who gets a seat,
- a ranked waitlist for everyone else,
- a list of rejected entries, each with a reason,
- and a summary showing how fair and how full the result is.

It also handles what happens next: cancellations (the waitlist moves up automatically) and mistakes (an undo for the last cancellation).

## 2. Assumptions and simplifications

The brief is deliberately incomplete, so here is what we decided.

**About the event**

| # | Assumption | Why |
|---|---|---|
| A1 | One event is allocated at a time. Each event has one fixed seat count, known in advance. | Matches the brief; multi-event preference matching is a different (harder) problem. |
| A2 | There are three event types — Workshop, Guest Lecture, Fest — and each uses a slightly different priority rule. | The brief names these three. A fest is not a workshop; relevance should not matter for a pro-show. |
| A3 | A seat count of 0 is allowed (venue cancelled, but we still keep a waitlist). A negative count is rejected. | Realistic, and a good edge case. |
| A4 | Each event type has a default maximum seats per request: 2 for workshops and lectures, 6 for fests. | Stops one person booking half the hall; fests are where friends and clubs go together. |
| A5 | Workshops keep 10% of seats as an *open quota* for students outside the relevant departments; guest lectures keep 25%; fests have none. | Fairness to outsiders: otherwise a popular workshop can end up 100% one department every time. |

**About requests**

| # | Assumption | Why |
|---|---|---|
| A6 | A request can be for one or more seats (a student alone, or a club booking for members). | "Each with their own demand" in the brief. |
| A7 | Requests are **all-or-nothing**. A group asking for 4 is never given 2. | A club of 4 cannot use 2 pit passes; splitting groups causes disputes. |
| A8 | Registration happens within a single day, recorded as `HH:MM` (24-hour). | Keeps time comparison simple. Multi-day windows would need dates. |
| A9 | One request per student. If a student submits twice, we keep the **earlier** one and reject the later one. | Re-submitting should not improve your position. |
| A10 | We trust the history fields given to us (year, whether the student missed out last time, number of past no-shows). | In a real system these come from the registration database; verifying them is out of scope. |
| A11 | Data is entered in the program (sample datasets) or typed in at the menu. There is no file upload. | File handling was not part of the course. |

**What we left out on purpose**

- Seat *positions* (front row vs back row). We allocate seats, not specific chairs.
- Payment, ticket printing, emails.
- Allocation that runs live as each request arrives. We allocate once, after registration closes, then handle cancellations live. Allocating at close is fairer: under live allocation, early registrations would decide everything, which is just first come, first served.

## 3. The priority rule

Every valid request gets a **score**. Higher score means a stronger claim.

```
score = base + relevance + year + fairness        (never below 1)
```

| Part | Default rule | Workshop | Guest Lecture | Fest |
|---|---|---|---|---|
| Base | 10 | 10 | 10 | 10 |
| Relevance | +40 if the student's department is relevant | +50 (40 + 10 hands-on bonus) | +40 | 0 — open to all |
| Year | +5 × year (5 to 20) | same | same, **+10 extra for final-years** | 0 |
| Fairness | +25 if they missed out on a seat at the last event; −15 per past no-show, capped at −45 | same | same | same |

**Tie-breaks** (when two scores are equal), in order:
1. earlier registration time wins,
2. then the smaller student ID (so the result is always the same for the same input).

**Why these numbers.** We wanted relevance to matter more than seniority, and seniority to matter less than an unlucky history. A relevant first-year (10 + 40 + 5 = 55) beats a non-relevant final-year (10 + 0 + 20 = 30). A non-relevant student who missed out last time (+25) can catch up with a relevant student who has a no-show record. The no-show penalty is capped, so people with a bad record can still get a seat when there is room; they are just placed further back.

**Worked example** — Rohan Saxena, Data Science, Year 3, missed out on the last event, applying to the *Hands-on Python* workshop:

```
base 10 + relevance 50 + year 15 + fairness 25 = 100   → ranked #1
```

The program prints this breakdown for any student (menu option 8 → status), so every decision can be explained to the student.

## 4. Decomposition

We split the problem into the steps below. Each step is one module, owned by one team member. Full pseudocode is in [`PSEUDOCODE.md`](PSEUDOCODE.md). The flowcharts are in [`flowcharts/`](flowcharts/).

```
raw requests ──► VALIDATE & DEDUPLICATE ──► SCORE ──► RANK (quick sort) ──► ALLOCATE (greedy)
                        │                                                         │
                  rejected + reason                                     allocated + waitlist
                                                                                  │
                                                     CANCEL ─► PROMOTE FROM WAITLIST ─► UNDO
                                                                                  │
                                                                      REPORT + COMPARE + BENCHMARK
```

| Step | Module | Owner |
|---|---|---|
| Data model, event types, scoring rules | `models.py` | Devarshi Raj Parasar |
| Result object, cancellation, promotion, undo | `seat_manager.py` | Devarshi Raj Parasar |
| Waitlist queue, undo stack (linked lists) | `data_structures.py` | Soham Senapati |
| Quick sort, ranking order, shuffle | `sorting.py` | Soham Senapati |
| Input validation, duplicate removal, safe input | `validation.py` | Rajarshi Chakraborty |
| Test datasets (3 normal, 7 edge, random generator) | `sample_data.py` | Rajarshi Chakraborty |
| Greedy, FCFS and lottery allocators | `allocators.py` | Aayush Makwana |
| Menu and program flow | `main.py` | Aayush Makwana |
| DP optimum and brute-force check | `optimal.py` | Shivansh Gupta |
| Output tables, fairness metrics, comparison, speed test | `reports.py` | Shivansh Gupta |

![Allocation flowchart](flowcharts/allocation_flow.png)

![Cancellation and undo flowchart](flowcharts/cancellation_flow.png)

## 5. Choice of algorithm and justification

### What we use: greedy priority allocation

1. Rank all valid requests by score (then time, then ID) using our own quick sort.
2. *(If the event has an open quota)* walk the ranked list and fill the reserved seats with the best-ranked students from other departments.
3. Walk the ranked list again. If a request fits in the seats left, allocate it. If not, put it on the waitlist **and keep going**, because a smaller request further down may still fit.

This is the value-to-weight greedy from the knapsack session, adapted. If we treat *seats* as weight and *score × seats* as value, then value ÷ weight is exactly the score, so "sort by ratio" becomes "sort by priority".

### What we compared it against

| Method | Idea | Problem |
|---|---|---|
| First come, first served | Rank by registration time only | Ignores relevance and history; rewards speed, not need |
| Random lottery | Shuffle, then fill | Fair in the sense that everyone has the same chance, but the most relevant students lose out as often as anyone |
| Optimal (DP knapsack) | Choose the set of requests with the highest total *score × seats* that fits | Gives the best total, but may leave out a higher-ranked student to pack seats better (see below). Slower. |
| Brute force | Try every subset | Correct but O(2ⁿ); only used to check the DP |

### Why greedy over the alternatives

**1. It never lets a lower-ranked request jump the queue.**
We measure fairness with **queue-jumps**: a waitlisted student W and a served student S, where W ranks above S *and* W needed no more seats than S got. In that case W could have had S's seats and was passed over.

Greedy (without the quota) always has **zero** queue-jumps. Here is why. When greedy reached W, W didn't fit, so W.seats > seats left at that moment. Seats left only go down as greedy moves through the list. By the time greedy reached S, seats left were no more than before, and S fitted, so S.seats ≤ seats left < W.seats. That contradicts W.seats ≤ S.seats. We also check this on 150 random events in `tests/check_allocators.py`.

The DP does not have this property. On the fest case it reaches the same best total as greedy, but serves only **5 groups instead of 8**, and creates **3 queue-jumps**. It does this by choosing big groups that happen to fill the hall exactly.

**2. It is almost always optimal anyway.**
On the three sample events, greedy reaches 100% of the DP optimum. The only exception is the guest lecture, where the open quota deliberately trades 0.9% of value for diversity. On 100 to 2,000 random requests, greedy reaches 99.98–100% of the optimum. Requests are small (1–6 seats) compared with the hall, so the gaps that greedy leaves are tiny.

**3. It is fast.**

| Method | Time | Space |
|---|---|---|
| Greedy | O(n log n) average for the quick sort + O(n) to fill | O(n) |
| FCFS | O(n log n) + O(n) | O(n) |
| Lottery | O(n) shuffle + O(n) | O(n) |
| DP optimum | O(n × S), where S = number of seats | O(n × S) table |
| Brute force | O(2ⁿ × n) | O(n) |

At 2,000 requests and 2,000 seats, greedy takes about 2–5 ms, and the DP builds a 4-million-cell table and takes about 500 ms. Brute force doubles with every extra request: 18 requests already means 262,144 subsets.

**4. It can be explained.** "You were ranked 17th with a score of 45 (base 10 + relevance 0 + year 10 + missed last event 25), and 16 seats were filled before you" is an explanation a student can accept. "The optimiser found a better packing without you" is not.

### Why quick sort, and why a random pivot

Quick sort is O(n log n) on average, against O(n²) for the bubble and selection sorts we also studied. We tried the course version, which uses the first element as pivot. It has a weakness: if the list is already sorted, every split is lopsided. That gives O(n²) time and a recursion depth of n, which crashes Python at about 1,000 items. Requests usually arrive already sorted by registration time, so the FCFS ordering would hit exactly this worst case. We swap a random element into the pivot position first, which makes the bad case very unlikely. `tests/check_structures.py` sorts 3,000 already-sorted items to show it works.

## 6. Data structures and why each one

| Structure | Where | Why this and not something else |
|---|---|---|
| **Queue** (linked list with head *and* tail pointer) | Waitlist | The waitlist is first-in, first-out in rank order. A Python list's `pop(0)` is O(n). Our queue does enqueue and dequeue in O(1). This is the "add a tail pointer" improvement from the Queue session. |
| **Stack** (linked list, head = top) | Undo history | Undo always reverses the most recent action first, which is LIFO. Push and pop are O(1). |
| **Dictionary** | Status lookup by student ID; duplicate detection; DP traceback | O(1) average lookup by key (hashing). "What's my status?" is one lookup, not a scan. |
| **Set** | Relevant departments; IDs chosen by DP; IDs served in the quota phase | We only ever ask "is X in here?", which is O(1) with hashing. |
| **List** | Allocated requests, ranked lists | Ordered, indexable, easy to sort and loop over. |
| **2-D list** | DP table | The tabulation grid from the knapsack session. |
| **Classes and inheritance** | `Event` → `Workshop`, `GuestLecture`, `Fest`; `Allocator` → four methods | Each event type overrides only the part of the scoring that differs, using `super()` for the rest. Each allocator overrides only its ordering rule. The comparison then runs all of them through the same code. |

## 7. Edge cases

All of these are in `sample_data.py` (menu option 4) and checked in `tests/check_allocators.py` and `tests/check_validation.py`.

| # | Case | Expected behaviour | Result |
|---|---|---|---|
| 1 | Event with **0 seats** | Nobody allocated; everyone waitlisted in rank order | ✔ |
| 2 | **More seats than demand** | Everyone served; seats left over reported | ✔ 5 of 50 filled |
| 3 | **Dirty data** — duplicate, 0 seats, 7 seats, unknown department, year 5, seats = "two", time 25:61, missing field, blank ID, negative no-shows, messy capitalisation | Each bad entry rejected with a clear reason; good entries still processed; messy-but-valid entry cleaned up | ✔ 10 rejected, 2 kept, `s430 / "  omkar joshi "` → `S430 / Omkar Joshi` |
| 4 | **Everyone tied** on score | Registration time decides, regardless of input order | ✔ |
| 5 | **No requests** | Clean empty report, no crash | ✔ |
| 6 | **Big request doesn't fit** | Skipped, not a stopping point; a smaller lower-ranked request takes the last seat | ✔ |
| 7 | **Invalid event** (−10 seats) | Event rejected before allocation | ✔ |
| — | Cancel twice / cancel unknown ID / undo with nothing to undo | Clear message, no change | ✔ |
| — | Bad menu input (`abc`, `-5`, `9:5`, `maybe`) | Asked again, never crashes | ✔ |

## 8. Testing

Each member wrote checks for their own modules, kept in the `tests/` folder. Each file runs on its own and prints `PASS` or `FAIL` per check. We wrote them as plain scripts rather than with `unittest` or `pytest`, because neither was part of the course. Run them from the project folder with `python -m`, so they can import the modules next to `main.py`.

| File | Owner | Checks | What it covers |
|---|---|---|---|
| `tests/check_models.py` | Devarshi Raj Parasar | 33 | Time parsing, every scoring rule for every event type, score floor, quota maths, cancel → promote → withdraw → undo → undo sequence |
| `tests/check_structures.py` | Soham Senapati | 32 | Queue FIFO, tail pointer after every kind of removal, stack LIFO, quick sort on 200 random lists, tie-breaking, 3,000 sorted items, shuffle |
| `tests/check_validation.py` | Rajarshi Chakraborty | 36 | Every rejection reason, duplicate handling, clean-up, all sample data valid and oversubscribed |
| `tests/check_allocators.py` | Aayush Makwana | 19 | 150 random events: never over capacity, everyone accounted for, nothing on the waitlist that fits, greedy has zero queue-jumps; quota behaviour; every edge case |
| `tests/check_optimal.py` | Shivansh Gupta | 15 | DP = brute force on 60 random cases; DP ≥ greedy; DP choice really fits; fest shows DP queue-jumps; report helpers |
| **Total** | | **135** | all pass |

```
python -m tests.check_models
python -m tests.check_structures
python -m tests.check_validation
python -m tests.check_allocators
python -m tests.check_optimal
```

Some checks use random data, so each run tests new inputs.

## 9. Results

**Method comparison** (menu option 5). Value = Σ score × seats. The lottery row changes every run.

*Workshop — 20 seats, 28 requests, 36 seats demanded*

| Method | Seats | Served | Value | % of best | Queue-jumps | Relevant share |
|---|---|---|---|---|---|---|
| Greedy (with 10% quota) | 20 | 15 | 1380 | 100.0 | 0 | 85.0% |
| First come first served | 20 | 15 | 980 | 71.0 | 62 | 55.0% |
| Random lottery (one run) | 20 | 16 | 990 | 71.7 | 63 | 50.0% |
| Optimal (DP) | 20 | 15 | 1380 | 100.0 | 0 | 85.0% |

*Guest lecture — 30 seats, 30 requests, 45 seats demanded*

| Method | Seats | Served | Value | % of best | Queue-jumps | Relevant share |
|---|---|---|---|---|---|---|
| Greedy (with 25% quota) | 30 | 22 | 1735 | 99.1 | 4 | 76.7% |
| Greedy (no quota) | 30 | 22 | 1750 | 100.0 | 0 | 80.0% |
| First come first served | 30 | 21 | 1410 | 80.6 | 78 | 53.3% |
| Optimal (DP) | 30 | 22 | 1750 | 100.0 | 0 | 80.0% |

The quota costs 0.9% of value and causes 4 queue-jumps. In return, 7 seats are guaranteed to students from other departments. That is a choice we made deliberately, and the numbers show exactly what it costs.

*Fest — 24 seats, 14 requests (several club groups of 5–6), 50 seats demanded*

| Method | Seats | Served | Value | % of best | Queue-jumps |
|---|---|---|---|---|---|
| Greedy | 24 | **8** | 415 | 100.0 | **0** |
| First come first served | 24 | 7 | 261 | 62.9 | 8 |
| Optimal (DP) | 24 | **5** | 415 | 100.0 | **3** |

This is the clearest case for greedy: the same total value, 3 more groups served, and no queue-jumps.

**Speed** (menu option 6; timings vary by machine)

| Requests | Seats | Greedy | FCFS | DP | Greedy % of best |
|---|---|---|---|---|---|
| 100 | 100 | 0.2 ms | 0.1 ms | 1.2 ms | 100.0 |
| 500 | 500 | 1.0 ms | 0.8 ms | 30 ms | 99.98–100 |
| 1,000 | 1,000 | 2.0 ms | 1.9 ms | 136 ms | 100.0 |
| 2,000 | 2,000 | ~5 ms | 4.2 ms | 505 ms | 100.0 |

| Requests | Subsets brute force tries | Brute force | DP | Same answer |
|---|---|---|---|---|
| 8 | 256 | 0.2 ms | 0.02 ms | yes |
| 12 | 4,096 | 2.8 ms | 0.02 ms | yes |
| 16 | 65,536 | 49 ms | 0.04 ms | yes |
| 18 | 262,144 | 270 ms | 0.06 ms | yes |

Full outputs for every demo are saved in [`sample_output/`](sample_output/).

## 10. How to run

Requirements: Python 3.8 or later. No external packages.

```
cd campus-events-seat-allocation
python main.py
```

Menu:

```
1. Normal case 1: Workshop (relevant departments first)
2. Normal case 2: Guest lecture with an open quota
3. Normal case 3: Fest with group bookings, then cancellations
4. Edge cases
5. Compare greedy with FCFS, lottery and the optimal DP
6. Speed test and brute-force check
7. Enter your own event and requests
8. Manage the last allocation (status, cancel, undo)
0. Exit
```

**Suggested live demo (about 3 minutes):** 1 → 3 → 4 (scroll to edge cases 3 and 6) → 5 (pick Fest) → 8 (status of `S305`, cancel `S303`, undo).

## 11. Course concepts used

We were limited to what was taught this term. Every construct in the code comes from the session notebooks:

| Session / notebook | Used in |
|---|---|
| Variables, operators, `input()` / `print()`, f-strings, `.format`-style output | everywhere; `validation.py` input helpers |
| Conditionals, Boolean logic | validation rules, menu, scoring |
| Loops, `break` / `continue`, `range`, `enumerate` | everywhere |
| Strings — `strip`, `split`, `upper`, `lower`, `title`, `isdigit`, slicing, `*` repetition | time parsing, input clean-up, table formatting |
| Lists, tuples, dictionaries, sets | data model, lookups, duplicate removal |
| Functions — default and keyword arguments, returning several values, nested functions, functions passed as arguments | `quick_sort(…, comes_before)`, `rebuild_waitlist` |
| Recursion | quick sort |
| OOP — classes, `__init__`, `__str__`, `__len__` | `SeatRequest`, `Event`, `AllocationResult`, `Waitlist` |
| Inheritance — overriding, `super()` | event types, allocators |
| Linked lists, Stack, Queue | `data_structures.py` |
| Algorithm efficiency, timing with `time.time()` | `reports.py` speed test |
| Search, sorting (quick sort), `random.randint` | `sorting.py` |
| Greedy, brute force with `itertools.combinations`, DP tabulation | `allocators.py`, `optimal.py` |
| Hashing (dict / set performance) | status lookup, membership tests |

Things we chose **not** to use because they weren't covered: file reading and CSV, `try`/`except`, `lambda`, `heapq`, `collections.deque`, `random.shuffle` / `random.seed`. Where we needed one of these, we built it ourselves. For example, the Fisher–Yates shuffle uses `randint`, and input checks use `isdigit` instead of exceptions.

## 12. Limitations and what we would do next

- **Weights are our judgement.** 40 for relevance and 25 for missing out are defensible but not data-driven. With real attendance data, we would tune them, e.g. raise the no-show penalty if no-shows really waste seats.
- **Within-day timestamps only.** A multi-day registration window would need dates.
- **Single event.** A fest with several events at once would need students to rank events, which is a matching problem (stable matching) rather than a ranking one.
- **History fields are trusted.** In production these would be pulled from records, not typed in.
- **Seats are interchangeable.** No seat map or accessibility seating.
- **Undo is one level of history per action.** It reverses actions strictly in reverse order. Undoing an older action while keeping a newer one is not supported.

## 13. AI usage

*Team: edit this section so it accurately describes your own process before you submit.*

We used Claude (Anthropic) as a coding and writing assistant. We gave it the brief, our course notebooks, and a hard constraint: use only concepts from those notebooks. It helped draft the code, the pseudocode and flowcharts, this documentation and the slide deck.

What we did ourselves:
- chose the track and set the constraints,
- reviewed the design choices (priority weights, all-or-nothing requests, the open quota),
- ran every demo and all 135 checks,
- and checked that nothing outside the syllabus was used.

Where we disagreed with or changed a suggestion: *[team to fill in]*
