from models import SeatRequest, time_to_minutes

REQUIRED_FIELDS = ["student_id", "name", "department", "year", "seats", "registered_at"]


def validate_event(event):
    if type(event.total_seats) != int:
        return False, "Seat count must be a whole number"
    if event.total_seats < 0:
        return False, "Seat count cannot be negative"
    if type(event.max_seats_per_request) != int or event.max_seats_per_request < 1:
        return False, "Each request must be allowed at least 1 seat"
    if event.open_quota_percent < 0 or event.open_quota_percent > 100:
        return False, "Open quota must be between 0 and 100 percent"
    return True, "OK"


def validate_request(raw, event, known_departments):
    for field in REQUIRED_FIELDS:
        if field not in raw:
            return False, "Missing field: " + field
    if type(raw["student_id"]) != str or raw["student_id"].strip() == "":
        return False, "Student ID is empty"
    if type(raw["name"]) != str or raw["name"].strip() == "":
        return False, "Name is empty"
    if raw["department"] not in known_departments:
        return False, "Unknown department: " + str(raw["department"])
    if type(raw["year"]) != int or raw["year"] < 1 or raw["year"] > 4:
        return False, "Year must be 1, 2, 3 or 4"
    if type(raw["seats"]) != int:
        return False, "Seats must be a whole number, got " + str(raw["seats"])
    if raw["seats"] < 1:
        return False, "Must ask for at least 1 seat"
    if raw["seats"] > event.max_seats_per_request:
        return False, "Asked for " + str(raw["seats"]) + " seats, limit is " + str(event.max_seats_per_request)
    if time_to_minutes(raw["registered_at"]) == -1:
        return False, "Bad registration time: " + str(raw["registered_at"])
    no_shows = raw.get("no_shows", 0)
    if type(no_shows) != int or no_shows < 0:
        return False, "No-show count must be 0 or more"
    missed = raw.get("missed_last_event", False)
    if missed != True and missed != False:
        return False, "missed_last_event must be True or False"
    return True, "OK"


def make_request(raw, request_number):
    return SeatRequest(
        request_number,
        raw["student_id"].strip().upper(),
        raw["name"].strip().title(),
        raw["department"],
        raw["year"],
        raw["seats"],
        raw["registered_at"].strip(),
        raw.get("missed_last_event", False),
        raw.get("no_shows", 0),
    )


def label_of(raw, request_number):
    if "student_id" in raw and type(raw["student_id"]) == str and raw["student_id"].strip() != "":
        return raw["student_id"].strip().upper()
    return "Entry #" + str(request_number)


def keep_earliest(requests):
    earliest = {}
    duplicates = []
    for request in requests:
        student_id = request.student_id
        if student_id not in earliest:
            earliest[student_id] = request
        else:
            kept = earliest[student_id]
            if request.registered_minutes < kept.registered_minutes:
                earliest[student_id] = request
                duplicates.append((kept, request))
            else:
                duplicates.append((request, kept))
    unique = []
    for request in requests:
        if earliest[request.student_id] is request:
            unique.append(request)
    return unique, duplicates


def clean_requests(raw_requests, event, known_departments):
    valid = []
    invalid = []
    for position, raw in enumerate(raw_requests):
        request_number = position + 1
        is_valid, reason = validate_request(raw, event, known_departments)
        if is_valid:
            valid.append(make_request(raw, request_number))
        else:
            invalid.append({"label": label_of(raw, request_number), "reason": reason})
    unique, duplicates = keep_earliest(valid)
    for dropped, kept in duplicates:
        invalid.append({"label": dropped.student_id, "reason": "Duplicate request at " + dropped.registered_at + " (kept the one at " + kept.registered_at + ")"})
    return unique, invalid


def ask_text(prompt):
    answer = input(prompt).strip()
    while answer == "":
        print("  Please type something.")
        answer = input(prompt).strip()
    return answer


def is_whole_number_between(text, low, high):
    if not text.isdigit():
        return False
    number = int(text)
    return number >= low and number <= high


def ask_int(prompt, low, high):
    answer = input(prompt).strip()
    while not is_whole_number_between(answer, low, high):
        print(f"  Please enter a whole number from {low} to {high}.")
        answer = input(prompt).strip()
    return int(answer)


def ask_yes_no(prompt):
    answer = input(prompt + " (yes/no): ").strip().lower()
    while answer not in ["yes", "no", "y", "n"]:
        print("  Please answer yes or no.")
        answer = input(prompt + " (yes/no): ").strip().lower()
    return answer == "yes" or answer == "y"


def ask_time(prompt):
    answer = input(prompt).strip()
    while time_to_minutes(answer) == -1:
        print("  Please use 24-hour HH:MM, for example 09:05.")
        answer = input(prompt).strip()
    return answer


def ask_choice(prompt, options):
    for number, option in enumerate(options):
        print(f"  {number + 1}. {option}")
    choice = ask_int(prompt, 1, len(options))
    return options[choice - 1]
