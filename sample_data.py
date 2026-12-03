import random
from models import Workshop, GuestLecture, Fest, Event, minutes_to_time

DEPARTMENTS = ["Economics", "Computer Science", "Data Science", "Mathematics", "Management", "Psychology", "Design", "Humanities"]


def student(student_id, name, department, year, seats, registered_at, missed_last_event=False, no_shows=0):
    return {
        "student_id": student_id,
        "name": name,
        "department": department,
        "year": year,
        "seats": seats,
        "registered_at": registered_at,
        "missed_last_event": missed_last_event,
        "no_shows": no_shows,
    }


def workshop_case():
    event = Workshop("W01", "Hands-on Python for Data Analysis", 20, ["Computer Science", "Data Science"])
    requests = [
        student("S101", "Aarav Mehta", "Computer Science", 2, 1, "09:00"),
        student("S102", "Diya Sharma", "Economics", 1, 1, "09:01"),
        student("S103", "Kabir Nair", "Data Science", 3, 2, "09:02"),
        student("S104", "Ananya Iyer", "Psychology", 2, 1, "09:03", True),
        student("S105", "Vihaan Gupta", "Computer Science", 1, 1, "09:05", False, 2),
        student("S106", "Saanvi Reddy", "Data Science", 4, 1, "09:06"),
        student("S107", "Arjun Das", "Mathematics", 3, 2, "09:08"),
        student("S108", "Ira Kulkarni", "Design", 1, 1, "09:10"),
        student("S109", "Reyansh Bose", "Computer Science", 3, 2, "09:11"),
        student("S110", "Myra Pillai", "Economics", 4, 1, "09:13", True),
        student("S111", "Advik Menon", "Data Science", 2, 1, "09:15"),
        student("S112", "Kiara Joshi", "Management", 2, 2, "09:16"),
        student("S113", "Ayaan Khan", "Computer Science", 4, 1, "09:18"),
        student("S114", "Anika Rao", "Humanities", 3, 1, "09:20"),
        student("S115", "Dhruv Chatterjee", "Data Science", 1, 2, "09:21", False, 1),
        student("S116", "Navya Banerjee", "Mathematics", 2, 1, "09:24", True),
        student("S117", "Ishaan Verma", "Computer Science", 2, 1, "09:25"),
        student("S118", "Sara Thomas", "Economics", 3, 2, "09:27"),
        student("S119", "Rohan Saxena", "Data Science", 3, 1, "09:30", True),
        student("S120", "Meera Krishnan", "Design", 4, 1, "09:32"),
        student("S121", "Aditya Malhotra", "Computer Science", 1, 2, "09:35"),
        student("S122", "Tara Desai", "Psychology", 1, 1, "09:36"),
        student("S123", "Krish Agarwal", "Data Science", 2, 1, "09:40", False, 3),
        student("S124", "Zoya Siddiqui", "Mathematics", 4, 2, "09:42"),
        student("S125", "Yash Patil", "Computer Science", 3, 1, "09:45"),
        student("S126", "Pari Dutta", "Management", 1, 1, "09:47"),
        student("S127", "Arnav Bhat", "Data Science", 4, 2, "09:50"),
        student("S128", "Riya Kapoor", "Economics", 2, 1, "09:52"),
    ]
    return event, requests


def lecture_case():
    event = GuestLecture("L01", "The Economics of Climate Policy", 30, ["Economics", "Management"])
    requests = [
        student("S201", "Aditi Rao", "Economics", 4, 1, "10:00"),
        student("S202", "Neil Fernandes", "Computer Science", 2, 2, "10:01"),
        student("S203", "Pooja Hegde", "Management", 3, 2, "10:02"),
        student("S204", "Kunal Shah", "Economics", 1, 1, "10:02", False, 1),
        student("S205", "Fatima Sheikh", "Humanities", 4, 1, "10:04", True),
        student("S206", "Rahul Prasad", "Economics", 2, 2, "10:05"),
        student("S207", "Sneha Ghosh", "Psychology", 3, 1, "10:06"),
        student("S208", "Varun Kamath", "Management", 4, 2, "10:08"),
        student("S209", "Lakshmi Narayan", "Mathematics", 2, 1, "10:09"),
        student("S210", "Harsh Vardhan", "Economics", 3, 1, "10:11", True),
        student("S211", "Nisha Bhatt", "Design", 1, 2, "10:12"),
        student("S212", "Om Tiwari", "Economics", 1, 2, "10:14"),
        student("S213", "Ritika Sen", "Management", 2, 1, "10:15"),
        student("S214", "Samar Gill", "Data Science", 4, 1, "10:17"),
        student("S215", "Tanvi Jain", "Economics", 4, 2, "10:18", False, 2),
        student("S216", "Uday Kiran", "Computer Science", 1, 1, "10:20"),
        student("S217", "Vani Murthy", "Humanities", 2, 2, "10:21"),
        student("S218", "Wasim Akhtar", "Management", 1, 1, "10:23"),
        student("S219", "Yamini Rao", "Economics", 2, 1, "10:24"),
        student("S220", "Zubin Irani", "Psychology", 4, 2, "10:26"),
        student("S221", "Bhavya Arora", "Economics", 3, 2, "10:27"),
        student("S222", "Chirag Mittal", "Mathematics", 3, 1, "10:29", True),
        student("S223", "Deepa Nair", "Management", 3, 1, "10:31"),
        student("S224", "Eshan Roy", "Data Science", 2, 2, "10:33"),
        student("S225", "Gauri Pandey", "Economics", 1, 1, "10:35"),
        student("S226", "Hriday Sinha", "Design", 3, 1, "10:36"),
        student("S227", "Jahnavi Reddy", "Management", 4, 1, "10:38"),
        student("S228", "Karan Oberoi", "Economics", 2, 2, "10:40", False, 1),
        student("S229", "Leela Menon", "Humanities", 1, 1, "10:41"),
        student("S230", "Manav Chopra", "Economics", 3, 1, "10:43"),
    ]
    return event, requests


def fest_case():
    event = Fest("F01", "Spring Fest Pro-Show Pit Passes", 24)
    requests = [
        student("S301", "Dance Club (Ria)", "Design", 2, 6, "11:00"),
        student("S302", "Aman Batra", "Economics", 1, 2, "11:00"),
        student("S303", "Quiz Club (Neel)", "Mathematics", 3, 5, "11:01"),
        student("S304", "Shreya Pal", "Psychology", 2, 3, "11:02", True),
        student("S305", "Music Club (Tejas)", "Computer Science", 4, 6, "11:03", False, 2),
        student("S306", "Gaurav Lal", "Management", 3, 1, "11:04"),
        student("S307", "Drama Club (Isha)", "Humanities", 2, 6, "11:05"),
        student("S308", "Kavya Nanda", "Data Science", 1, 4, "11:06", True),
        student("S309", "Mohit Rana", "Economics", 4, 2, "11:07"),
        student("S310", "Prerna Bajaj", "Design", 1, 1, "11:09"),
        student("S311", "Film Club (Arjun)", "Humanities", 3, 6, "11:10"),
        student("S312", "Siddharth Jain", "Computer Science", 2, 3, "11:12"),
        student("S313", "Tanya Bhalla", "Psychology", 3, 2, "11:13", False, 1),
        student("S314", "Vikram Sethi", "Mathematics", 1, 1, "11:15"),
    ]
    return event, requests


def edge_cases():
    cases = []

    cases.append({
        "title": "Zero seats",
        "note": "Event has no seats at all. Everyone should be waitlisted, nobody allocated.",
        "event": Workshop("E01", "Cancelled-venue Workshop", 0, ["Design"]),
        "requests": [
            student("S401", "Asha Kumar", "Design", 2, 1, "08:00"),
            student("S402", "Bilal Ahmed", "Economics", 3, 1, "08:05"),
        ],
    })

    cases.append({
        "title": "More seats than demand",
        "note": "Supply is larger than demand. Everyone should get a seat and seats are left over.",
        "event": GuestLecture("E02", "Library Orientation", 50, ["Humanities"]),
        "requests": [
            student("S411", "Charu Lata", "Humanities", 1, 2, "08:00"),
            student("S412", "Dev Anand", "Economics", 2, 1, "08:02"),
            student("S413", "Ela Bose", "Design", 3, 2, "08:03"),
        ],
    })

    cases.append({
        "title": "Dirty data",
        "note": "Duplicates, bad seat counts, unknown department, bad time, missing field. Bad entries are rejected with a reason; the rest are still allocated.",
        "event": Workshop("E03", "Excel Modelling Bootcamp", 4, ["Economics"]),
        "requests": [
            student("S421", "Farhan Ali", "Economics", 2, 1, "09:10"),
            student("S421", "Farhan Ali", "Economics", 2, 1, "09:05"),
            student("S422", "Gita Rao", "Economics", 3, 0, "09:06"),
            student("S423", "Hari Om", "Economics", 1, 7, "09:07"),
            student("S424", "Indu Shah", "Astrology", 2, 1, "09:08"),
            student("S425", "Jai Singh", "Economics", 5, 1, "09:09"),
            student("S426", "Kiran Bedi", "Management", 2, "two", "09:11"),
            student("S427", "Lata Iyer", "Economics", 2, 1, "25:61"),
            {"student_id": "S428", "name": "Mira Nair", "department": "Economics", "year": 1, "registered_at": "09:12"},
            student("", "No Name", "Economics", 1, 1, "09:13"),
            student("S429", "Nikhil Rao", "Psychology", 3, 1, "09:14", False, -1),
            student("s430", "  omkar joshi ", "Design", 1, 2, "09:15"),
        ],
    })

    cases.append({
        "title": "Everyone tied",
        "note": "Same department, year and history, so every score is equal. Registration time must break the tie.",
        "event": Fest("E04", "Open Mic Night", 3),
        "requests": [
            student("S443", "Pranav C", "Economics", 2, 1, "18:02"),
            student("S441", "Pranav A", "Economics", 2, 1, "18:00"),
            student("S444", "Pranav D", "Economics", 2, 1, "18:03"),
            student("S442", "Pranav B", "Economics", 2, 1, "18:01"),
        ],
    })

    cases.append({
        "title": "No requests",
        "note": "Nobody applied. The program should report empty lists, not crash.",
        "event": GuestLecture("E05", "8 AM Saturday Lecture", 40, ["Mathematics"]),
        "requests": [],
    })

    cases.append({
        "title": "Big request does not fit",
        "note": "After the top group takes 4 of 5 seats, the next request (3 seats) cannot fit, so it is skipped and a smaller, lower-ranked request takes the last seat.",
        "event": Fest("E06", "Rooftop Stargazing", 5),
        "requests": [
            student("S451", "Astro Club (Uma)", "Mathematics", 3, 4, "20:00", True),
            student("S452", "Vir Das", "Economics", 2, 3, "20:01", True),
            student("S453", "Wren Paul", "Design", 1, 1, "20:02"),
            student("S454", "Xavier Lobo", "Psychology", 2, 1, "20:03"),
        ],
    })

    cases.append({
        "title": "Invalid event",
        "note": "Negative seat count. The event itself is rejected before any allocation runs.",
        "event": Event("E07", "Typo Event", -10, ["Economics"]),
        "requests": [
            student("S461", "Yogi Raj", "Economics", 1, 1, "07:00"),
        ],
    })

    return cases


def all_normal_cases():
    return [workshop_case(), lecture_case(), fest_case()]


def generate_requests(count):
    requests = []
    for number in range(count):
        registered_at = minutes_to_time(random.randint(480, 1080))
        department = DEPARTMENTS[random.randint(0, len(DEPARTMENTS) - 1)]
        requests.append(student(
            "R" + str(10000 + number),
            "Student " + str(number + 1),
            department,
            random.randint(1, 4),
            random.randint(1, 4),
            registered_at,
            random.randint(1, 5) == 1,
            random.randint(0, 3),
        ))
    return requests
