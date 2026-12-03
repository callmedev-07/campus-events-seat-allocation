from validation import validate_event, validate_request, clean_requests, keep_earliest, is_whole_number_between
from sample_data import student, workshop_case, lecture_case, fest_case, edge_cases, generate_requests, DEPARTMENTS
from models import Event, Workshop

results = []


def check(label, passed):
    results.append(passed)
    if passed:
        print("PASS  " + label)
    else:
        print("FAIL  " + label)


def reason_for(raw, event):
    return validate_request(raw, event, DEPARTMENTS)[1]


event = Workshop("W", "Test", 10, ["Economics"])

check("valid event passes", validate_event(event)[0])
check("negative seats fail", not validate_event(Event("E", "Bad", -1, []))[0])
check("zero seats is allowed", validate_event(Event("E", "Empty", 0, []))[0])
check("text seat count fails", not validate_event(Event("E", "Bad", "ten", []))[0])
check("quota over 100% fails", not validate_event(Event("E", "Bad", 10, [], 2, 150))[0])

good = student("S1", "Asha", "Economics", 2, 1, "09:00")
check("good request passes", validate_request(good, event, DEPARTMENTS)[0])
check("missing seats is caught", reason_for({"student_id": "S1", "name": "A", "department": "Economics", "year": 1, "registered_at": "09:00"}, event) == "Missing field: seats")
check("blank ID is caught", reason_for(student("  ", "Asha", "Economics", 2, 1, "09:00"), event) == "Student ID is empty")
check("blank name is caught", reason_for(student("S1", "", "Economics", 2, 1, "09:00"), event) == "Name is empty")
check("unknown department is caught", reason_for(student("S1", "Asha", "Astrology", 2, 1, "09:00"), event).startswith("Unknown department"))
check("year 0 is caught", reason_for(student("S1", "Asha", "Economics", 0, 1, "09:00"), event) == "Year must be 1, 2, 3 or 4")
check("year as text is caught", reason_for(student("S1", "Asha", "Economics", "2", 1, "09:00"), event) == "Year must be 1, 2, 3 or 4")
check("0 seats is caught", reason_for(student("S1", "Asha", "Economics", 2, 0, "09:00"), event) == "Must ask for at least 1 seat")
check("too many seats is caught", reason_for(student("S1", "Asha", "Economics", 2, 3, "09:00"), event) == "Asked for 3 seats, limit is 2")
check("seats as text is caught", reason_for(student("S1", "Asha", "Economics", 2, "one", "09:00"), event).startswith("Seats must be a whole number"))
check("bad time is caught", reason_for(student("S1", "Asha", "Economics", 2, 1, "9 am"), event).startswith("Bad registration time"))
check("negative no-shows are caught", reason_for(student("S1", "Asha", "Economics", 2, 1, "09:00", False, -2), event) == "No-show count must be 0 or more")
check("missed flag must be True/False", reason_for(student("S1", "Asha", "Economics", 2, 1, "09:00", "yes"), event) == "missed_last_event must be True or False")

raw = [
    student("S1", "Asha", "Economics", 2, 1, "09:10"),
    student("S2", "Bala", "Economics", 2, 1, "09:00"),
    student("S1", "Asha", "Economics", 2, 1, "09:05"),
    student("s3", "  chitra  ", "Design", 1, 1, "09:20"),
    student("S4", "Dev", "Economics", 2, 9, "09:30"),
]
valid, invalid = clean_requests(raw, event, DEPARTMENTS)
check("3 unique valid requests remain", len(valid) == 3)
check("2 entries rejected (bad seats + duplicate)", len(invalid) == 2)
kept = None
for request in valid:
    if request.student_id == "S1":
        kept = request
check("earliest duplicate (09:05) is the one kept", kept is not None and kept.registered_at == "09:05")
ids = []
tidied = False
for request in valid:
    ids.append(request.student_id)
    if request.student_id == "S3" and request.name == "Chitra":
        tidied = True
check("IDs are upper-cased and names tidied", tidied)
check("submission order is kept for the rest", ids[0] == "S2")

unique, duplicates = keep_earliest([])
check("no requests means no duplicates", unique == [] and duplicates == [])

check("whole number check accepts 5 in 1-8", is_whole_number_between("5", 1, 8))
check("whole number check rejects 9 in 1-8", not is_whole_number_between("9", 1, 8))
check("whole number check rejects -1", not is_whole_number_between("-1", 0, 8))
check("whole number check rejects text", not is_whole_number_between("two", 0, 8))

for case in [workshop_case(), lecture_case(), fest_case()]:
    case_event, case_requests = case
    demand = 0
    for raw_request in case_requests:
        demand = demand + raw_request["seats"]
    case_valid, case_invalid = clean_requests(case_requests, case_event, DEPARTMENTS)
    check(case_event.title + ": all sample requests are valid", len(case_invalid) == 0)
    check(case_event.title + ": demand (" + str(demand) + ") is more than seats (" + str(case_event.total_seats) + ")", demand > case_event.total_seats)

check("7 edge cases are defined", len(edge_cases()) == 7)
generated = generate_requests(300)
gen_valid, gen_invalid = clean_requests(generated, Event("G", "Generated", 100, ["Economics"], 4), DEPARTMENTS)
check("300 generated requests are all valid", len(gen_valid) == 300 and len(gen_invalid) == 0)

print()
print(str(results.count(True)) + " of " + str(len(results)) + " checks passed")
