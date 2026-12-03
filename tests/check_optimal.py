import random
from optimal import OptimalAllocator, best_selection, best_by_brute_force
from allocators import GreedyPriorityAllocator, FirstComeFirstServedAllocator, run_allocation, score_requests
from reports import fit, fit_right, total_priority_value, priority_inversions, utilisation, relevant_share
from validation import clean_requests
from sample_data import fest_case, workshop_case, generate_requests, DEPARTMENTS
from models import Event

results = []


def check(label, passed):
    results.append(passed)
    if passed:
        print("PASS  " + label)
    else:
        print("FAIL  " + label)


def random_case(count, seats):
    event = Event("R", "Random", seats, ["Economics"], 4, 0)
    valid, invalid = clean_requests(generate_requests(count), event, DEPARTMENTS)
    score_requests(event, valid)
    return event, valid


dp_matches_brute = True
dp_at_least_greedy = True
dp_fits = True
for trial in range(60):
    seats = random.randint(0, 20)
    event, valid = random_case(random.randint(0, 12), seats)
    dp_value, dp_ids = best_selection(valid, seats)
    brute_value, brute_ids = best_by_brute_force(valid, seats)
    if dp_value != brute_value:
        dp_matches_brute = False
    greedy = GreedyPriorityAllocator(False).allocate(event, valid)
    if dp_value < total_priority_value(greedy):
        dp_at_least_greedy = False
    chosen_seats = 0
    chosen_value = 0
    for request in valid:
        if request.student_id in dp_ids:
            chosen_seats = chosen_seats + request.seats
            chosen_value = chosen_value + request.priority_value()
    if chosen_seats > seats or chosen_value != dp_value:
        dp_fits = False
check("DP finds the same best value as brute force (60 random cases)", dp_matches_brute)
check("DP is never worse than greedy on total value", dp_at_least_greedy)
check("the requests DP picks really fit and add up to its value", dp_fits)

check("empty input gives value 0", best_selection([], 10)[0] == 0)
event, valid = random_case(5, 0)
check("zero seats gives value 0", best_selection(valid, 0)[0] == 0)

event, raw = fest_case()
dp = run_allocation(event, raw, OptimalAllocator(), DEPARTMENTS)
greedy = run_allocation(event, raw, GreedyPriorityAllocator(), DEPARTMENTS)
fcfs = run_allocation(event, raw, FirstComeFirstServedAllocator(), DEPARTMENTS)
check("fest: DP reaches the greedy value", total_priority_value(dp) >= total_priority_value(greedy))
check("fest: greedy has 0 queue-jumps", priority_inversions(greedy) == 0)
check("fest: DP can have queue-jumps even at the best value", priority_inversions(dp) > 0)
check("fest: FCFS scores lower than greedy", total_priority_value(fcfs) < total_priority_value(greedy))

event, raw = workshop_case()
greedy = run_allocation(event, raw, GreedyPriorityAllocator(), DEPARTMENTS)
check("utilisation of a full workshop is 100", utilisation(greedy) == 100.0)
check("relevant share of the workshop is 85", relevant_share(greedy) == 85.0)

check("fit pads short text", fit("ab", 5) == "ab   ")
check("fit cuts long text", fit("abcdefgh", 5) == "abcd~")
check("fit_right pads on the left", fit_right(7, 3) == "  7")
check("fit works on numbers", fit(42, 4) == "42  ")

print()
print(str(results.count(True)) + " of " + str(len(results)) + " checks passed")
