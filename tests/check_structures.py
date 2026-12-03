import random
from data_structures import Waitlist, ActionHistory
from sorting import quick_sort, sort_by_priority, sort_by_registration, shuffle, is_in_order, ranks_before, registered_before
from models import SeatRequest, minutes_to_time

results = []


def check(label, passed):
    results.append(passed)
    if passed:
        print("PASS  " + label)
    else:
        print("FAIL  " + label)


def make(student_id, score, minutes):
    request = SeatRequest(0, student_id, "Test", "Economics", 1, 1, minutes_to_time(minutes))
    request.score = score
    return request


def random_requests(count):
    requests = []
    for number in range(count):
        requests.append(make("R" + str(10000 + number), random.randint(1, 100), random.randint(480, 1080)))
    return requests


queue = Waitlist()
check("new waitlist is empty", queue.is_empty() and len(queue) == 0)
check("dequeue on empty returns None", queue.dequeue() is None)
check("peek on empty returns None", queue.peek() is None)
a = make("A", 10, 500)
b = make("B", 10, 501)
c = make("C", 10, 502)
queue.enqueue(a)
queue.enqueue(b)
queue.enqueue(c)
check("FIFO: front is A", queue.peek() is a)
check("size is 3", queue.size() == 3)
check("position of C is 3", queue.position_of("C") == 3)
check("position of missing is -1", queue.position_of("Z") == -1)
check("dequeue returns A first", queue.dequeue() is a)
check("then B", queue.dequeue() is b)
check("then C", queue.dequeue() is c)
check("tail resets when queue empties", queue.tail is None and queue.head is None)
queue.enqueue(a)
check("enqueue after emptying works", queue.peek() is a and queue.tail.data is a)

queue = Waitlist()
for request in [a, b, c]:
    queue.enqueue(request)
check("remove tail returns it", queue.remove("C") is c)
check("tail moved back to B", queue.tail.data is b)
queue.enqueue(c)
check("enqueue after removing tail keeps order", queue.to_list() == [a, b, c])
check("remove middle", queue.remove("B") is b and queue.to_list() == [a, c])
check("remove head", queue.remove("A") is a and queue.to_list() == [c])
check("remove missing returns None", queue.remove("Z") is None)
check("remove last item empties queue", queue.remove("C") is c and queue.is_empty() and queue.tail is None)
check("empty waitlist prints nicely", str(queue) == "(empty waitlist)")

history = ActionHistory()
check("empty history pop returns None", history.pop() is None)
history.push({"label": "first"})
history.push({"label": "second"})
check("LIFO: peek is latest", history.peek()["label"] == "second")
check("history prints latest first", str(history) == "LATEST -> second -> first")
check("pop returns latest", history.pop()["label"] == "second")
check("size after pop is 1", history.size() == 1)

empty = []
quick_sort(empty, 0, -1, ranks_before)
check("sorting an empty list works", empty == [])
check("sorting one item works", len(sort_by_priority([a])) == 1)

all_sorted = True
for trial in range(200):
    data = random_requests(random.randint(0, 60))
    if not is_in_order(sort_by_priority(data), ranks_before):
        all_sorted = False
    if not is_in_order(sort_by_registration(data), registered_before):
        all_sorted = False
check("quick sort orders 200 random lists by priority and by time", all_sorted)

tied = [make("T3", 50, 600), make("T1", 50, 600), make("T2", 50, 599)]
ordered = sort_by_priority(tied)
check("ties broken by time, then by ID", ordered[0].student_id == "T2" and ordered[1].student_id == "T1" and ordered[2].student_id == "T3")

data = random_requests(50)
before = data[:]
sort_by_priority(data)
check("sorting returns a copy and leaves the input alone", data == before)

big = sort_by_registration(random_requests(3000))
again = sort_by_registration(big)
check("re-sorting 3000 already-sorted items is fine (random pivot)", is_in_order(again, registered_before))

mixed = shuffle(data)
same_items = len(mixed) == len(data)
for request in data:
    if request not in mixed:
        same_items = False
check("shuffle keeps every item exactly once", same_items)

print()
print(str(results.count(True)) + " of " + str(len(results)) + " checks passed")
