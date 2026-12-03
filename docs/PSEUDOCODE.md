# Pseudocode — CampusEvents Fair Seat Allocation

Plain-language pseudocode for every major step. The flowcharts in `docs/flowcharts/` show the same logic visually.

---

## 0. Overall program

```
START
  show menu
  REPEAT until user chooses Exit
      read choice (must be a whole number in range)
      IF choice is a sample case       → ALLOCATE(event, requests) and PRINT result
      IF choice is fest case           → also run CANCELLATION DEMO
      IF choice is edge cases          → for each edge case: ALLOCATE and PRINT
      IF choice is compare             → run every method on the same data, PRINT table
      IF choice is speed test          → time greedy, FCFS, DP for growing n; DP vs brute force
      IF choice is custom              → ask for event + requests, ALLOCATE, PRINT
      IF choice is manage              → status / cancel / undo on last result
END
```

## 1. ALLOCATE(event, raw_requests, method)

```
IF event is not valid (seats < 0, bad limits) THEN
    report reason and STOP

valid, rejected ← CLEAN(raw_requests, event)
FOR each request in valid
    request.score ← SCORE(event, request)
result ← method.ALLOCATE(event, valid)
attach rejected entries to result
RETURN result
```

## 2. CLEAN(raw_requests, event)

```
valid ← empty list,  rejected ← empty list
FOR each raw entry (numbered 1, 2, 3 …)
    IF a required field is missing                       → reject "Missing field"
    ELSE IF student ID or name is blank                  → reject
    ELSE IF department not in known departments          → reject
    ELSE IF year is not a whole number 1–4               → reject
    ELSE IF seats is not a whole number                  → reject
    ELSE IF seats < 1 or seats > event's per-request max → reject
    ELSE IF registration time is not a valid HH:MM       → reject
    ELSE IF no-shows < 0, or missed flag not True/False  → reject
    ELSE tidy it (ID upper-case, name title-case) and add to valid

earliest ← empty dictionary   (student ID → request)
FOR each request in valid
    IF student ID not in earliest        → store it
    ELSE keep whichever registered earlier; reject the other as "Duplicate"
RETURN requests kept in earliest (in original order), rejected
```

## 3. SCORE(event, request)

```
base      ← 10
relevance ← 40 if request.department is in event's relevant departments, else 0
              Workshop:      +10 more if relevant (hands-on, prior skills matter)
              Fest:          always 0 (open to all)
year      ← 5 × year
              Guest Lecture: +10 more for final-year students (last chance)
              Fest:          always 0
fairness  ← +25 if the student missed out on a seat at the last event
            − 15 per past no-show, but the penalty is capped at 45
total     ← base + relevance + year + fairness
IF total < 1 THEN total ← 1
RETURN total
```

## 4. RANK — quick sort with a random pivot

```
COMES_BEFORE(a, b):
    IF a.score ≠ b.score                         RETURN a.score > b.score
    IF a.registered_minutes ≠ b.registered_minutes RETURN a earlier than b
    RETURN a.student_id < b.student_id

QUICK_SORT(items, low, high):
    IF low < high
        p ← PARTITION(items, low, high)
        QUICK_SORT(items, low, p − 1)
        QUICK_SORT(items, p + 1, high)

PARTITION(items, low, high):
    swap items[low] with items[random index between low and high]
    pivot ← items[low];  i ← low;  j ← high
    WHILE i < j
        move i right while items[i] does NOT come before pivot … (pivot ranks ≤)
        move j left  while pivot comes before items[j]
        IF i < j THEN swap items[i], items[j]
    swap items[low], items[j]
    RETURN j
```

## 5. GREEDY PRIORITY ALLOCATION (main algorithm)

```
ranked ← QUICK_SORT copy of requests by COMES_BEFORE
seats_left ← event.total_seats

reserved ← event.total_seats × open_quota_percent ÷ 100   (rounded down)
IF reserved > 0                                        ── Phase 1: open quota
    FOR each request in ranked
        IF request is NOT from a relevant department AND request.seats ≤ reserved
            allocate it;  reserved ← reserved − seats;  seats_left ← seats_left − seats

FOR each request in ranked not yet allocated           ── Phase 2: everyone
    IF request.seats ≤ seats_left
        allocate it;  seats_left ← seats_left − seats
    ELSE
        ENQUEUE request on waitlist      (it keeps its rank order)
```

Requests are all-or-nothing: a group asking for 4 seats gets 4 or goes to the waitlist.
A request that does not fit is **skipped, not a stopping point** — smaller requests further down can still use the remaining seats.

## 6. Comparison methods

```
FIRST COME FIRST SERVED: same as Phase 2, but ranked by registration time only
RANDOM LOTTERY:          same as Phase 2, but on a shuffled copy
    SHUFFLE (Fisher–Yates): FOR i from last index down to 1
                                j ← random integer 0..i;  swap items[i], items[j]
```

## 7. OPTIMAL (DP knapsack) — used as a benchmark

```
weight of a request = its seats,   value = score × seats,   capacity = total seats
table ← (n + 1) × (capacity + 1) grid of zeros
FOR i from 1 to n
    FOR s from 1 to capacity
        IF request i fits in s
            table[i][s] ← max( value_i + table[i−1][s − seats_i],  table[i−1][s] )
        ELSE
            table[i][s] ← table[i−1][s]
walk back from table[n][capacity]: if a row changed the value, request i was chosen
allocate the chosen requests; waitlist the rest
```

Brute force (only for checking DP on ≤ 18 requests): try every subset with
`combinations`, keep the best total value that fits.

## 8. CANCEL(student_id)

```
IF student has no valid request             → "not found"
IF student is WAITLISTED
    remove from waitlist; mark CANCELLED
    PUSH {withdraw, request} onto undo stack
IF student is ALLOCATED
    remove from allocated; seats_left ← seats_left + their seats; mark CANCELLED
    promoted ← empty list
    REPEAT for every request on the waitlist (front to back, once)
        DEQUEUE it
        IF it fits in seats_left → allocate it, add to promoted
        ELSE keep it aside
    ENQUEUE the kept-aside requests again (same order)
    PUSH {cancel, request, promoted} onto undo stack
OTHERWISE                                   → "nothing to cancel"
```

## 9. UNDO

```
action ← POP undo stack;  IF none → "nothing to undo"
IF action is withdraw
    put the request back on the waitlist at its original rank position
IF action is cancel
    FOR each promoted request: take its seats back
    put promoted requests back on the waitlist in original rank order
    allocate the cancelled request again
```

## 10. Fairness check — "queue-jumps"

```
jumps ← 0
FOR each served request S
    FOR each waitlisted request W
        IF W ranks before S AND W.seats ≤ S.seats
            jumps ← jumps + 1      (W could have used S's seats but was passed over)
RETURN jumps
```
