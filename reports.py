import time
from allocators import GreedyPriorityAllocator, FirstComeFirstServedAllocator, LotteryAllocator, run_allocation, score_requests
from optimal import OptimalAllocator, best_selection, best_by_brute_force
from sorting import sort_by_priority, ranks_before
from validation import clean_requests
from sample_data import generate_requests, DEPARTMENTS
from models import Event

WIDTH = 78


def fit(text, width):
    text = str(text)
    if len(text) > width:
        return text[:width - 1] + "~"
    return text + " " * (width - len(text))


def fit_right(text, width):
    text = str(text)
    if len(text) >= width:
        return text[:width]
    return " " * (width - len(text)) + text


def print_header(title):
    print()
    print("=" * WIDTH)
    print(" " + title)
    print("=" * WIDTH)


def print_sub_header(title):
    print()
    print("-- " + title + " " + "-" * (WIDTH - len(title) - 4))


def request_row(position, request):
    return (fit_right(position, 3) + "  " + fit(request.student_id, 6) + fit(request.name, 20)
            + fit(request.department, 17) + fit_right(request.year, 2) + fit_right(request.seats, 6)
            + fit_right(request.score, 7) + "   " + request.registered_at)


def request_table_heading():
    return fit_right("#", 3) + "  " + fit("ID", 6) + fit("Name", 20) + fit("Department", 17) + fit_right("Yr", 2) + fit_right("Seats", 6) + fit_right("Score", 7) + "   Time"


def print_requests(requests):
    if len(requests) == 0:
        print("  (none)")
        return
    print(request_table_heading())
    for position, request in enumerate(requests):
        print(request_row(position + 1, request))


def print_result(result):
    event = result.event
    print_header(event.title + "  |  method: " + result.method)
    print(" " + str(event))
    print_sub_header("Allocated, in rank order")
    print_requests(sort_by_priority(result.allocated))
    print_sub_header("Waitlist, front first")
    print_requests(result.waitlist.to_list())
    print_sub_header("Rejected entries")
    if len(result.invalid_entries) == 0:
        print("  (none)")
    for entry in result.invalid_entries:
        print("  " + fit(entry["label"], 10) + entry["reason"])
    print_summary(result)


def print_summary(result):
    event = result.event
    served = len(result.allocated)
    asked = served + len(result.waitlist)
    print_sub_header("Summary")
    print(f"  Seats filled        : {result.seats_filled()} of {event.total_seats}  ({utilisation(result)}%)")
    print(f"  Requests served     : {served} of {asked} valid requests")
    print(f"  On waitlist         : {len(result.waitlist)}")
    print(f"  Rejected entries    : {len(result.invalid_entries)}")
    print(f"  Seats to relevant   : {relevant_share(result)}% of filled seats")
    print(f"  Queue-jumps         : {priority_inversions(result)}")
    print(f"  Time taken          : {round(result.time_taken * 1000, 3)} ms")


def utilisation(result):
    if result.event.total_seats == 0:
        return 0.0
    return round(result.seats_filled() * 100 / result.event.total_seats, 1)


def relevant_share(result):
    filled = result.seats_filled()
    if filled == 0:
        return 0.0
    relevant_seats = 0
    for request in result.allocated:
        if result.event.is_relevant(request):
            relevant_seats = relevant_seats + request.seats
    return round(relevant_seats * 100 / filled, 1)


def total_priority_value(result):
    total = 0
    for request in result.allocated:
        total = total + request.priority_value()
    return total


def priority_inversions(result):
    count = 0
    waiting = result.waitlist.to_list()
    for served in result.allocated:
        for left_out in waiting:
            if ranks_before(left_out, served) and left_out.seats <= served.seats:
                count += 1
    return count


def print_score_breakdown(event, request):
    parts = event.score_breakdown(request)
    print(f"  Score for {request.student_id} {request.name} at this {event.kind()}:")
    print(f"    base {parts['base']} + relevance {parts['relevance']} + year {parts['year']} + fairness {parts['fairness']} = {parts['total']}")
    print("    (scores below 1 are raised to 1; ties are broken by earlier registration time)")


def print_status(result, student_id):
    status, request = result.status_of(student_id)
    print(f"  {student_id}: {status}")
    if status == "WAITLISTED":
        print(f"  Position on waitlist: {result.waitlist_position(student_id)} of {len(result.waitlist)}")
    if status == "REJECTED" and student_id in result.reasons:
        print(f"  Reason: {result.reasons[student_id]}")
    if request is not None:
        print_score_breakdown(result.event, request)


def comparison_allocators():
    return [
        GreedyPriorityAllocator(True),
        GreedyPriorityAllocator(False),
        FirstComeFirstServedAllocator(),
        LotteryAllocator(),
        OptimalAllocator(),
    ]


def compare_methods(event, raw_requests):
    print_header("Method comparison: " + event.title)
    print(" " + str(event))
    allocators = comparison_allocators()
    results = []
    for allocator in allocators:
        results.append(run_allocation(event, raw_requests, allocator, DEPARTMENTS))
    best_value = total_priority_value(results[len(results) - 1])
    print()
    print(fit("Method", 25) + fit_right("Seats", 7) + fit_right("Served", 8) + fit_right("Value", 8) + fit_right("% best", 8) + fit_right("Jumps", 7) + fit_right("Rel %", 7) + fit_right("ms", 8))
    print("-" * WIDTH)
    for result in results:
        value = total_priority_value(result)
        percent = 100
        if best_value > 0:
            percent = round(value * 100 / best_value, 1)
        print(fit(result.method, 25) + fit_right(result.seats_filled(), 7) + fit_right(len(result.allocated), 8)
              + fit_right(value, 8) + fit_right(percent, 8) + fit_right(priority_inversions(result), 7)
              + fit_right(relevant_share(result), 7) + fit_right(round(result.time_taken * 1000, 2), 8))
    print()
    print("  Value  = sum of (score x seats) over everyone served; higher means seats went to stronger claims.")
    print("  Jumps  = pairs where someone ranked lower got seats while a higher-ranked request")
    print("           of the same size or smaller was left out.")
    print("  Rel %  = share of filled seats that went to students from relevant departments.")
    print("  The lottery is random, so its row changes every run.")
    return results


def time_method(allocator, event, requests):
    start = time.time()
    allocator.allocate(event, requests)
    return time.time() - start


def benchmark(sizes):
    print_header("Speed test: how running time grows with the number of requests")
    print(fit_right("Requests", 9) + fit_right("Seats", 8) + fit_right("Greedy ms", 12) + fit_right("FCFS ms", 10) + fit_right("DP ms", 11) + fit_right("Greedy % of best", 18))
    print("-" * WIDTH)
    for size in sizes:
        seats = size
        event = Event("B", "Benchmark", seats, ["Economics", "Data Science"], 4, 0)
        valid, invalid = clean_requests(generate_requests(size), event, DEPARTMENTS)
        score_requests(event, valid)
        greedy_time = time_method(GreedyPriorityAllocator(False), event, valid)
        fcfs_time = time_method(FirstComeFirstServedAllocator(), event, valid)
        dp_time = time_method(OptimalAllocator(), event, valid)
        greedy_value = total_priority_value(GreedyPriorityAllocator(False).allocate(event, valid))
        best_value, chosen = best_selection(sort_by_priority(valid), seats)
        percent = 100
        if best_value > 0:
            percent = round(greedy_value * 100 / best_value, 2)
        print(fit_right(len(valid), 9) + fit_right(seats, 8) + fit_right(round(greedy_time * 1000, 2), 12)
              + fit_right(round(fcfs_time * 1000, 2), 10) + fit_right(round(dp_time * 1000, 2), 11) + fit_right(percent, 18))
    print()
    print("  Seats are set to about 40% of total demand, so most events are oversubscribed.")
    print("  Greedy is O(n log n) for the sort plus O(n) to fill seats.")
    print("  DP is O(n x S): it grows with requests AND seats, and builds an (n+1) x (S+1) table.")


def brute_force_check(sizes):
    print_header("Checking the DP against brute force on small inputs")
    print(fit_right("Requests", 9) + fit_right("Seats", 7) + fit_right("Brute ms", 12) + fit_right("DP ms", 10) + fit_right("Subsets tried", 15) + fit_right("Same answer", 13))
    print("-" * WIDTH)
    for size in sizes:
        seats = size
        event = Event("B", "Check", seats, ["Economics"], 4, 0)
        valid, invalid = clean_requests(generate_requests(size), event, DEPARTMENTS)
        score_requests(event, valid)
        start = time.time()
        brute_value, brute_ids = best_by_brute_force(valid, seats)
        brute_time = time.time() - start
        start = time.time()
        dp_value, dp_ids = best_selection(valid, seats)
        dp_time = time.time() - start
        same = "yes"
        if brute_value != dp_value:
            same = "NO"
        print(fit_right(len(valid), 9) + fit_right(seats, 7) + fit_right(round(brute_time * 1000, 2), 12)
              + fit_right(round(dp_time * 1000, 2), 10) + fit_right(2 ** len(valid), 15) + fit_right(same, 13))
    print()
    print("  Brute force tries all 2^n subsets, so each extra request doubles its work.")
