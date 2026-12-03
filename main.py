from models import Workshop, GuestLecture, Fest
from allocators import GreedyPriorityAllocator, run_allocation
from validation import validate_event, ask_text, ask_int, ask_yes_no, ask_time, ask_choice
from sample_data import workshop_case, lecture_case, fest_case, edge_cases, student, DEPARTMENTS
from reports import print_header, print_sub_header, print_result, print_status, compare_methods, benchmark, brute_force_check

MENU = [
    "Normal case 1: Workshop (relevant departments first)",
    "Normal case 2: Guest lecture with an open quota",
    "Normal case 3: Fest with group bookings, then cancellations",
    "Edge cases",
    "Compare greedy with FCFS, lottery and the optimal DP",
    "Speed test and brute-force check",
    "Enter your own event and requests",
    "Manage the last allocation (status, cancel, undo)",
]


def allocate_and_show(event, raw_requests):
    is_valid, reason = validate_event(event)
    if not is_valid:
        print("  Event rejected: " + reason)
        return None
    result = run_allocation(event, raw_requests, GreedyPriorityAllocator(), DEPARTMENTS)
    print_result(result)
    return result


def show_promotions(promoted):
    if len(promoted) == 0:
        print("  Nobody on the waitlist fits the freed seats.")
    for request in promoted:
        print(f"  Promoted from waitlist: {request.student_id} {request.name} ({request.seats} seat(s))")


def cancellation_demo(result):
    print_header("Cancellations on the fest allocation")
    steps = ["S301", "S310", "S304"]
    for student_id in steps:
        status, request = result.status_of(student_id)
        print_sub_header("Request to cancel " + student_id + " (currently " + status + ")")
        done, message, promoted = result.cancel(student_id)
        print("  " + message)
        if done:
            show_promotions(promoted)
        print(f"  Seats left: {result.seats_left}   Waitlist: {result.waitlist}")
    print_sub_header("Undo the last action")
    done, message = result.undo_last()
    print("  " + message)
    print(f"  Seats left: {result.seats_left}   Waitlist: {result.waitlist}")
    print(f"  Action history: {result.history}")


def run_edge_cases():
    for number, case in enumerate(edge_cases()):
        print_header("Edge case " + str(number + 1) + ": " + case["title"])
        print("  Expectation: " + case["note"])
        allocate_and_show(case["event"], case["requests"])


def choose_case():
    names = ["Workshop", "Guest lecture", "Fest"]
    choice = ask_choice("Which case? ", names)
    if choice == "Workshop":
        return workshop_case()
    if choice == "Guest lecture":
        return lecture_case()
    return fest_case()


def ask_departments():
    print("  Departments:")
    for number, department in enumerate(DEPARTMENTS):
        print(f"    {number + 1}. {department}")
    chosen = []
    while len(chosen) == 0:
        answer = ask_text("  Relevant department numbers, separated by commas: ")
        for part in answer.split(","):
            part = part.strip()
            if part.isdigit() and int(part) >= 1 and int(part) <= len(DEPARTMENTS):
                department = DEPARTMENTS[int(part) - 1]
                if department not in chosen:
                    chosen.append(department)
        if len(chosen) == 0:
            print("  None of those numbers matched a department. Try again.")
    return chosen


def build_custom_event():
    kind = ask_choice("Event type: ", ["Workshop", "Guest Lecture", "Fest"])
    title = ask_text("Event title: ")
    seats = ask_int("Total seats (0-1000): ", 0, 1000)
    if kind == "Fest":
        return Fest("C01", title, seats)
    departments = ask_departments()
    if kind == "Workshop":
        return Workshop("C01", title, seats, departments)
    return GuestLecture("C01", title, seats, departments)


def build_custom_requests(event):
    count = ask_int("How many requests (0-50)? ", 0, 50)
    requests = []
    for number in range(count):
        print_sub_header("Request " + str(number + 1))
        student_id = ask_text("Student ID: ")
        name = ask_text("Name: ")
        department = ask_choice("Department: ", DEPARTMENTS)
        year = ask_int("Year (1-4): ", 1, 4)
        seats = ask_int(f"Seats (1-{event.max_seats_per_request}): ", 1, event.max_seats_per_request)
        registered_at = ask_time("Registration time (HH:MM): ")
        missed = ask_yes_no("Missed out on a seat at the last event?")
        no_shows = ask_int("Past no-shows (0-10): ", 0, 10)
        requests.append(student(student_id, name, department, year, seats, registered_at, missed, no_shows))
    return requests


def manage(result):
    if result is None:
        print("  Run an allocation first (options 1, 2, 3 or 7).")
        return
    options = ["Check a student's status", "Cancel a seat or leave the waitlist", "Undo the last cancellation or withdrawal", "Show the allocation again", "Show action history", "Back to main menu"]
    managing = True
    while managing:
        print_sub_header("Managing: " + result.event.title)
        choice = ask_choice("Choose: ", options)
        if choice == options[0]:
            print_status(result, ask_text("Student ID: ").upper())
        elif choice == options[1]:
            done, message, promoted = result.cancel(ask_text("Student ID: ").upper())
            print("  " + message)
            if done:
                show_promotions(promoted)
        elif choice == options[2]:
            done, message = result.undo_last()
            print("  " + message)
        elif choice == options[3]:
            print_result(result)
        elif choice == options[4]:
            print("  " + str(result.history))
        else:
            managing = False


def main():
    print_header("CampusEvents - Fair Seat Allocation")
    last_result = None
    running = True
    while running:
        print()
        for number, option in enumerate(MENU):
            print(f"  {number + 1}. {option}")
        print("  0. Exit")
        choice = ask_int("Choose an option: ", 0, len(MENU))
        if choice == 1:
            event, requests = workshop_case()
            last_result = allocate_and_show(event, requests)
        elif choice == 2:
            event, requests = lecture_case()
            last_result = allocate_and_show(event, requests)
        elif choice == 3:
            event, requests = fest_case()
            last_result = allocate_and_show(event, requests)
            if last_result is not None:
                cancellation_demo(last_result)
        elif choice == 4:
            run_edge_cases()
        elif choice == 5:
            event, requests = choose_case()
            compare_methods(event, requests)
        elif choice == 6:
            benchmark([100, 250, 500, 1000, 2000])
            brute_force_check([8, 12, 16, 18])
        elif choice == 7:
            event = build_custom_event()
            last_result = allocate_and_show(event, build_custom_requests(event))
        elif choice == 8:
            manage(last_result)
        else:
            running = False
            print("Goodbye.")


main()
