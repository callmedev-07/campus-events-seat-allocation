import random
from allocators import GreedyPriorityAllocator, FirstComeFirstServedAllocator, LotteryAllocator, run_allocation, score_requests
from validation import clean_requests
from sample_data import workshop_case, lecture_case, fest_case, edge_cases, generate_requests, student, DEPARTMENTS
from models import Event, GuestLecture
from sorting import is_in_order, registered_before

results = []


def check(label, passed):
    results.append(passed)
    if passed:
        print("PASS  " + label)
    else:
        print("FAIL  " + label)


def seats_used(result):
    total = 0
    for request in result.allocated:
        total = total + request.seats
    return total


def queue_jumps(result):
    count = 0
    for served in result.allocated:
        for left_out in result.waitlist.to_list():
            better = left_out.score > served.score or (left_out.score == served.score and left_out.registered_minutes < served.registered_minutes)
            if better and left_out.seats <= served.seats:
                count += 1
    return count


def everyone_accounted_for(result, valid_count):
    return len(result.allocated) + len(result.waitlist) == valid_count


never_over = True
always_accounted = True
greedy_never_jumps = True
nothing_left_that_fits = True
for trial in range(150):
    seats = random.randint(0, 60)
    event = Event("R", "Random", seats, ["Economics", "Data Science"], 4, 0)
    valid, invalid = clean_requests(generate_requests(random.randint(0, 40)), event, DEPARTMENTS)
    score_requests(event, valid)
    for allocator in [GreedyPriorityAllocator(False), FirstComeFirstServedAllocator(), LotteryAllocator()]:
        result = allocator.allocate(event, valid)
        if seats_used(result) > seats or result.seats_left < 0 or seats_used(result) != result.seats_filled():
            never_over = False
        if not everyone_accounted_for(result, len(valid)):
            always_accounted = False
        for waiting in result.waitlist.to_list():
            if waiting.seats <= result.seats_left:
                nothing_left_that_fits = False
    greedy = GreedyPriorityAllocator(False).allocate(event, valid)
    if queue_jumps(greedy) != 0:
        greedy_never_jumps = False
check("no method ever gives out more seats than exist (150 random events)", never_over)
check("every valid request ends up allocated or waitlisted", always_accounted)
check("no waitlisted request could still fit in the seats left", nothing_left_that_fits)
check("greedy without quota never lets a lower-ranked request jump the queue", greedy_never_jumps)

event, raw = workshop_case()
result = run_allocation(event, raw, GreedyPriorityAllocator(), DEPARTMENTS)
check("workshop: all 20 seats filled", result.seats_left == 0)
top = result.allocated[0]
for request in result.allocated:
    if request.score > top.score:
        top = request
check("workshop: highest score (Rohan, 100) is served", top.student_id == "S119")
check("workshop: lowest scores end up on the waitlist", result.status_of("S102")[0] == "WAITLISTED")

event, raw = lecture_case()
result = run_allocation(event, raw, GreedyPriorityAllocator(), DEPARTMENTS)
open_seats = 0
for request in result.allocated:
    if not event.is_relevant(request):
        open_seats = open_seats + request.seats
check("guest lecture: at least the 7 open-quota seats go to other departments", open_seats >= event.open_quota_seats())

no_quota = run_allocation(event, raw, GreedyPriorityAllocator(False), DEPARTMENTS)
outsiders_without_quota = 0
for request in no_quota.allocated:
    if not event.is_relevant(request):
        outsiders_without_quota = outsiders_without_quota + request.seats
check("quota really changes the outcome for outsiders", open_seats > outsiders_without_quota)

small = GuestLecture("Q", "Quota test", 4, ["Economics"])
quota_raw = [
    student("Q1", "Econ One", "Economics", 4, 1, "09:00"),
    student("Q2", "Econ Two", "Economics", 4, 1, "09:01"),
    student("Q3", "Econ Three", "Economics", 4, 1, "09:02"),
    student("Q4", "Econ Four", "Economics", 4, 1, "09:03"),
    student("Q5", "Design One", "Design", 1, 1, "09:04"),
]
quota_result = run_allocation(small, quota_raw, GreedyPriorityAllocator(), DEPARTMENTS)
check("25% of 4 seats = 1 open seat goes to the Design student", quota_result.status_of("Q5")[0] == "ALLOCATED")
check("so the 4th Economics student waits", quota_result.status_of("Q4")[0] == "WAITLISTED")

event, raw = fest_case()
fcfs = run_allocation(event, raw, FirstComeFirstServedAllocator(), DEPARTMENTS)
check("FCFS serves in registration order", is_in_order(fcfs.allocated, registered_before))

lottery_ok = True
for trial in range(30):
    lottery = run_allocation(event, raw, LotteryAllocator(), DEPARTMENTS)
    if lottery.seats_left < 0 or not everyone_accounted_for(lottery, len(raw)):
        lottery_ok = False
check("lottery stays within seats over 30 draws", lottery_ok)

cases = edge_cases()
zero = run_allocation(cases[0]["event"], cases[0]["requests"], GreedyPriorityAllocator(), DEPARTMENTS)
check("edge: zero seats means nobody allocated, all waitlisted", len(zero.allocated) == 0 and len(zero.waitlist) == 2)
plenty = run_allocation(cases[1]["event"], cases[1]["requests"], GreedyPriorityAllocator(), DEPARTMENTS)
check("edge: plenty of seats means everyone served", len(plenty.allocated) == 3 and plenty.waitlist.is_empty())
dirty = run_allocation(cases[2]["event"], cases[2]["requests"], GreedyPriorityAllocator(), DEPARTMENTS)
check("edge: dirty data keeps 2 valid, rejects 10", len(dirty.allocated) + len(dirty.waitlist) == 2 and len(dirty.invalid_entries) == 10)
tied = run_allocation(cases[3]["event"], cases[3]["requests"], GreedyPriorityAllocator(), DEPARTMENTS)
check("edge: tie goes to earlier registration (S444 at 18:03 waits)", tied.status_of("S444")[0] == "WAITLISTED")
empty = run_allocation(cases[4]["event"], cases[4]["requests"], GreedyPriorityAllocator(), DEPARTMENTS)
check("edge: no requests runs cleanly", len(empty.allocated) == 0 and empty.seats_left == 40)
skip = run_allocation(cases[5]["event"], cases[5]["requests"], GreedyPriorityAllocator(), DEPARTMENTS)
check("edge: 3-seat request skipped, 1-seat request takes the last seat", skip.status_of("S452")[0] == "WAITLISTED" and skip.status_of("S453")[0] == "ALLOCATED")

print()
print(str(results.count(True)) + " of " + str(len(results)) + " checks passed")
