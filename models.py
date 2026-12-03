class SeatRequest:
    def __init__(self, request_id, student_id, name, department, year, seats, registered_at, missed_last_event=False, no_shows=0):
        self.request_id = request_id
        self.student_id = student_id
        self.name = name
        self.department = department
        self.year = year
        self.seats = seats
        self.registered_minutes = time_to_minutes(registered_at)
        self.registered_at = minutes_to_time(self.registered_minutes)
        self.missed_last_event = missed_last_event
        self.no_shows = no_shows
        self.score = 0

    def priority_value(self):
        return self.score * self.seats

    def __str__(self):
        return f"{self.student_id} {self.name} ({self.department}, Y{self.year}) wants {self.seats} seat(s), score {self.score}, at {self.registered_at}"


def time_to_minutes(time_text):
    parts = str(time_text).strip().split(":")
    if len(parts) != 2:
        return -1
    hours_text = parts[0]
    minutes_text = parts[1]
    if not hours_text.isdigit() or not minutes_text.isdigit():
        return -1
    if len(hours_text) > 2 or len(minutes_text) != 2:
        return -1
    hours = int(hours_text)
    minutes = int(minutes_text)
    if hours > 23 or minutes > 59:
        return -1
    return hours * 60 + minutes


def minutes_to_time(total_minutes):
    hours_text = str(total_minutes // 60)
    minutes_text = str(total_minutes % 60)
    if len(hours_text) == 1:
        hours_text = "0" + hours_text
    if len(minutes_text) == 1:
        minutes_text = "0" + minutes_text
    return hours_text + ":" + minutes_text


class Event:
    def __init__(self, event_id, title, total_seats, relevant_departments, max_seats_per_request=4, open_quota_percent=0):
        self.event_id = event_id
        self.title = title
        self.total_seats = total_seats
        self.relevant_departments = set(relevant_departments)
        self.max_seats_per_request = max_seats_per_request
        self.open_quota_percent = open_quota_percent
        self.base_points = 10
        self.relevance_bonus = 40
        self.points_per_year = 5
        self.missed_event_bonus = 25
        self.no_show_penalty = 15
        self.max_no_show_penalty = 45

    def kind(self):
        return "Event"

    def is_relevant(self, request):
        return request.department in self.relevant_departments

    def relevance_points(self, request):
        if self.is_relevant(request):
            return self.relevance_bonus
        return 0

    def year_points(self, request):
        return request.year * self.points_per_year

    def fairness_points(self, request):
        points = 0
        if request.missed_last_event:
            points = points + self.missed_event_bonus
        penalty = request.no_shows * self.no_show_penalty
        if penalty > self.max_no_show_penalty:
            penalty = self.max_no_show_penalty
        return points - penalty

    def score_breakdown(self, request):
        breakdown = {
            "base": self.base_points,
            "relevance": self.relevance_points(request),
            "year": self.year_points(request),
            "fairness": self.fairness_points(request),
        }
        total = 0
        for part in breakdown.values():
            total = total + part
        if total < 1:
            total = 1
        breakdown["total"] = total
        return breakdown

    def priority_score(self, request):
        return self.score_breakdown(request)["total"]

    def open_quota_seats(self):
        return self.total_seats * self.open_quota_percent // 100

    def __str__(self):
        departments = ", ".join(sorted(self.relevant_departments))
        if departments == "":
            departments = "open to all"
        return f"[{self.kind()}] {self.title} | {self.total_seats} seats | relevant: {departments} | max {self.max_seats_per_request} per request | open quota {self.open_quota_percent}%"


class Workshop(Event):
    def __init__(self, event_id, title, total_seats, relevant_departments, max_seats_per_request=2, open_quota_percent=10):
        super().__init__(event_id, title, total_seats, relevant_departments, max_seats_per_request, open_quota_percent)
        self.hands_on_bonus = 10

    def kind(self):
        return "Workshop"

    def relevance_points(self, request):
        points = super().relevance_points(request)
        if points > 0:
            points = points + self.hands_on_bonus
        return points


class GuestLecture(Event):
    def __init__(self, event_id, title, total_seats, relevant_departments, max_seats_per_request=2, open_quota_percent=25):
        super().__init__(event_id, title, total_seats, relevant_departments, max_seats_per_request, open_quota_percent)
        self.final_year_bonus = 10

    def kind(self):
        return "Guest Lecture"

    def year_points(self, request):
        points = super().year_points(request)
        if request.year == 4:
            points = points + self.final_year_bonus
        return points


class Fest(Event):
    def __init__(self, event_id, title, total_seats, max_seats_per_request=6):
        super().__init__(event_id, title, total_seats, [], max_seats_per_request, 0)

    def kind(self):
        return "Fest"

    def relevance_points(self, request):
        return 0

    def year_points(self, request):
        return 0
