from data_structures import Waitlist, ActionHistory
from sorting import sorted_copy


class AllocationResult:
    def __init__(self, event, method):
        self.event = event
        self.method = method
        self.allocated = []
        self.waitlist = Waitlist()
        self.invalid_entries = []
        self.seats_left = event.total_seats
        self.status = {}
        self.requests_by_id = {}
        self.reasons = {}
        self.history = ActionHistory()
        self.processing_rank = {}
        self.time_taken = 0

    def record_order(self, ordered_requests):
        for position, request in enumerate(ordered_requests):
            self.processing_rank[request.student_id] = position

    def allocate(self, request):
        self.allocated.append(request)
        self.seats_left = self.seats_left - request.seats
        self.status[request.student_id] = "ALLOCATED"
        self.requests_by_id[request.student_id] = request

    def add_to_waitlist(self, request):
        self.waitlist.enqueue(request)
        self.status[request.student_id] = "WAITLISTED"
        self.requests_by_id[request.student_id] = request

    def add_invalid(self, entries):
        for entry in entries:
            self.invalid_entries.append(entry)
            if entry["label"] not in self.status:
                self.status[entry["label"]] = "REJECTED"
                self.reasons[entry["label"]] = entry["reason"]

    def seats_filled(self):
        return self.event.total_seats - self.seats_left

    def status_of(self, student_id):
        if student_id not in self.status:
            return "NOT FOUND", None
        if student_id not in self.requests_by_id:
            return self.status[student_id], None
        return self.status[student_id], self.requests_by_id[student_id]

    def promote_from_waitlist(self):
        promoted = []
        still_waiting = []
        while not self.waitlist.is_empty():
            request = self.waitlist.dequeue()
            if request.seats <= self.seats_left:
                self.allocate(request)
                promoted.append(request)
            else:
                still_waiting.append(request)
        for request in still_waiting:
            self.waitlist.enqueue(request)
        return promoted

    def cancel(self, student_id):
        if student_id not in self.requests_by_id:
            return False, "No valid request found for " + student_id, []
        current_status = self.status[student_id]
        request = self.requests_by_id[student_id]
        if current_status == "WAITLISTED":
            self.waitlist.remove(student_id)
            self.status[student_id] = "CANCELLED"
            self.history.push({"label": "withdraw " + student_id, "type": "withdraw", "request": request, "promoted": []})
            return True, student_id + " left the waitlist", []
        if current_status != "ALLOCATED":
            return False, student_id + " has no seat to cancel (status: " + current_status + ")", []
        self.allocated.remove(request)
        self.seats_left = self.seats_left + request.seats
        self.status[student_id] = "CANCELLED"
        promoted = self.promote_from_waitlist()
        self.history.push({"label": "cancel " + student_id, "type": "cancel", "request": request, "promoted": promoted})
        message = student_id + " cancelled " + str(request.seats) + " seat(s)"
        return True, message, promoted

    def rebuild_waitlist(self, extra_requests):
        waiting = self.waitlist.to_list()
        for request in extra_requests:
            waiting.append(request)
        self.waitlist.clear()
        rank = self.processing_rank

        def earlier_in_queue(first, second):
            return rank[first.student_id] < rank[second.student_id]

        for request in sorted_copy(waiting, earlier_in_queue):
            self.add_to_waitlist(request)

    def undo_last(self):
        action = self.history.pop()
        if action is None:
            return False, "Nothing to undo"
        request = action["request"]
        if action["type"] == "withdraw":
            self.rebuild_waitlist([request])
            return True, "Undo: " + request.student_id + " is back on the waitlist"
        for promoted_request in action["promoted"]:
            self.allocated.remove(promoted_request)
            self.seats_left = self.seats_left + promoted_request.seats
        self.rebuild_waitlist(action["promoted"])
        self.allocate(request)
        return True, "Undo: " + request.student_id + " has the seat(s) back, " + str(len(action["promoted"])) + " promotion(s) reversed"

    def waitlist_position(self, student_id):
        return self.waitlist.position_of(student_id)
