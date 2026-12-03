from models import SeatRequest, Event, Workshop, GuestLecture, Fest, time_to_minutes, minutes_to_time
from seat_manager import AllocationResult

results = []


def check(label, passed):
    results.append(passed)
    if passed:
        print("PASS  " + label)
    else:
        print("FAIL  " + label)


def make(student_id, department, year, seats, time_text, missed=False, no_shows=0):
    return SeatRequest(0, student_id, "Test " + student_id, department, year, seats, time_text, missed, no_shows)


check("09:05 is 545 minutes", time_to_minutes("09:05") == 545)
check("9:05 is accepted", time_to_minutes("9:05") == 545)
check("24:00 is rejected", time_to_minutes("24:00") == -1)
check("9:5 is rejected", time_to_minutes("9:5") == -1)
check("text is rejected", time_to_minutes("noon") == -1)
check("545 minutes prints as 09:05", minutes_to_time(545) == "09:05")
check("request stores time as HH:MM", make("A", "Economics", 1, 1, "9:05").registered_at == "09:05")

workshop = Workshop("W", "Test workshop", 10, ["Data Science"])
relevant = make("A", "Data Science", 2, 1, "09:00")
outsider = make("B", "Design", 2, 1, "09:00")
check("workshop gives relevant students 40 + 10 hands-on points", workshop.relevance_points(relevant) == 50)
check("workshop gives others 0 relevance points", workshop.relevance_points(outsider) == 0)
check("workshop score for relevant year 2 student is 70", workshop.priority_score(relevant) == 70)
check("workshop keeps 10% open quota (1 of 10 seats)", workshop.open_quota_seats() == 1)

lecture = GuestLecture("L", "Test lecture", 30, ["Economics"])
final_year = make("C", "Economics", 4, 1, "09:00")
check("guest lecture adds final-year bonus", lecture.year_points(final_year) == 30)
check("guest lecture keeps 25% open quota (7 of 30 seats)", lecture.open_quota_seats() == 7)

fest = Fest("F", "Test fest", 20)
check("fest ignores department", fest.relevance_points(relevant) == 0)
check("fest ignores year", fest.year_points(final_year) == 0)
check("fest has no relevant departments", len(fest.relevant_departments) == 0)

missed = make("D", "Design", 1, 1, "09:00", True, 0)
check("missing the last event adds 25", fest.priority_score(missed) == 35)
heavy_no_show = make("E", "Design", 1, 1, "09:00", False, 10)
check("no-show penalty is capped at 45 and score never drops below 1", fest.priority_score(heavy_no_show) == 1)
check("breakdown adds up", fest.score_breakdown(missed)["total"] == 35)

event = Event("X", "Small event", 3, ["Economics"])
first = make("S1", "Economics", 1, 2, "09:00")
second = make("S2", "Economics", 1, 1, "09:01")
third = make("S3", "Economics", 1, 1, "09:02")
fourth = make("S4", "Economics", 1, 2, "09:03")
for request in [first, second, third, fourth]:
    request.score = event.priority_score(request)
result = AllocationResult(event, "manual")
result.record_order([first, second, third, fourth])
result.allocate(first)
result.allocate(second)
result.add_to_waitlist(third)
result.add_to_waitlist(fourth)
check("seats left after allocating 3 of 3", result.seats_left == 0)
check("status lookup works", result.status_of("S2")[0] == "ALLOCATED")
check("unknown student is NOT FOUND", result.status_of("S99")[0] == "NOT FOUND")

done, message, promoted = result.cancel("S1")
check("cancelling S1 frees 2 seats and promotes S3 then S4 does not fit", done and len(promoted) == 1 and promoted[0].student_id == "S3")
check("one seat left after promotion", result.seats_left == 1)
check("S4 still waiting", result.status_of("S4")[0] == "WAITLISTED")

done, message, promoted = result.cancel("S1")
check("cannot cancel twice", not done)

done, message, promoted = result.cancel("S4")
check("waitlisted student can withdraw", done and result.waitlist.is_empty())

done, message = result.undo_last()
check("undo withdrawal puts S4 back", done and result.status_of("S4")[0] == "WAITLISTED")

done, message = result.undo_last()
check("undo cancellation gives S1 seats back", done and result.status_of("S1")[0] == "ALLOCATED")
check("undo reverses S3 promotion", result.status_of("S3")[0] == "WAITLISTED")
check("waitlist order restored", result.waitlist.position_of("S3") == 1 and result.waitlist.position_of("S4") == 2)
check("seats back to 0 left", result.seats_left == 0)

done, message = result.undo_last()
check("nothing left to undo", not done)

print()
print(str(results.count(True)) + " of " + str(len(results)) + " checks passed")
