from itertools import combinations
from allocators import Allocator
from sorting import sort_by_priority


def best_selection(requests, capacity):
    n = len(requests)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        current = requests[i - 1]
        for seats in range(1, capacity + 1):
            if current.seats <= seats:
                include = current.priority_value() + table[i - 1][seats - current.seats]
                exclude = table[i - 1][seats]
                table[i][seats] = max(include, exclude)
            else:
                table[i][seats] = table[i - 1][seats]
    chosen = set()
    seats = capacity
    for i in range(n, 0, -1):
        if table[i][seats] != table[i - 1][seats]:
            chosen.add(requests[i - 1].student_id)
            seats = seats - requests[i - 1].seats
    return table[n][capacity], chosen


def best_by_brute_force(requests, capacity):
    best_value = 0
    best_ids = set()
    for size in range(len(requests) + 1):
        for group in combinations(requests, size):
            total_seats = sum(request.seats for request in group)
            total_value = sum(request.priority_value() for request in group)
            if total_seats <= capacity and total_value > best_value:
                best_value = total_value
                best_ids = set([request.student_id for request in group])
    return best_value, best_ids


class OptimalAllocator(Allocator):
    def __init__(self):
        super().__init__("Optimal (DP)")

    def order_requests(self, requests):
        return sort_by_priority(requests)

    def fill_seats(self, result, ordered):
        best_value, chosen = best_selection(ordered, result.event.total_seats)
        for request in ordered:
            if request.student_id in chosen:
                result.allocate(request)
            else:
                result.add_to_waitlist(request)
