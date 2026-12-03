import time
from seat_manager import AllocationResult
from sorting import sort_by_priority, sort_by_registration, shuffle
from validation import clean_requests


class Allocator:
    def __init__(self, name):
        self.name = name

    def order_requests(self, requests):
        return requests[:]

    def fill_seats(self, result, ordered):
        for request in ordered:
            if request.seats <= result.seats_left:
                result.allocate(request)
            else:
                result.add_to_waitlist(request)

    def allocate(self, event, requests):
        result = AllocationResult(event, self.name)
        start = time.time()
        ordered = self.order_requests(requests)
        result.record_order(ordered)
        self.fill_seats(result, ordered)
        result.time_taken = time.time() - start
        return result


class GreedyPriorityAllocator(Allocator):
    def __init__(self, use_open_quota=True):
        if use_open_quota:
            super().__init__("Greedy priority")
        else:
            super().__init__("Greedy (no quota)")
        self.use_open_quota = use_open_quota

    def order_requests(self, requests):
        return sort_by_priority(requests)

    def fill_seats(self, result, ordered):
        event = result.event
        reserved_left = 0
        if self.use_open_quota:
            reserved_left = event.open_quota_seats()
        served_in_quota = set()
        if reserved_left > 0:
            for request in ordered:
                if not event.is_relevant(request) and request.seats <= reserved_left:
                    result.allocate(request)
                    reserved_left = reserved_left - request.seats
                    served_in_quota.add(request.student_id)
        remaining = []
        for request in ordered:
            if request.student_id not in served_in_quota:
                remaining.append(request)
        super().fill_seats(result, remaining)


class FirstComeFirstServedAllocator(Allocator):
    def __init__(self):
        super().__init__("First come first served")

    def order_requests(self, requests):
        return sort_by_registration(requests)


class LotteryAllocator(Allocator):
    def __init__(self):
        super().__init__("Random lottery")

    def order_requests(self, requests):
        return shuffle(requests)


def score_requests(event, requests):
    for request in requests:
        request.score = event.priority_score(request)


def run_allocation(event, raw_requests, allocator, known_departments):
    valid, invalid = clean_requests(raw_requests, event, known_departments)
    score_requests(event, valid)
    result = allocator.allocate(event, valid)
    result.add_invalid(invalid)
    return result
