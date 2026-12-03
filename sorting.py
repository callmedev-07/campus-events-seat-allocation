import random


def ranks_before(first, second):
    if first.score != second.score:
        return first.score > second.score
    if first.registered_minutes != second.registered_minutes:
        return first.registered_minutes < second.registered_minutes
    return first.student_id < second.student_id


def registered_before(first, second):
    if first.registered_minutes != second.registered_minutes:
        return first.registered_minutes < second.registered_minutes
    return first.student_id < second.student_id


def partition(items, low, high, comes_before):
    random_index = random.randint(low, high)
    items[low], items[random_index] = items[random_index], items[low]
    pivot = items[low]
    i = low
    j = high
    while i < j:
        while i <= high - 1 and not comes_before(pivot, items[i]):
            i += 1
        while j >= low + 1 and comes_before(pivot, items[j]):
            j -= 1
        if i < j:
            items[i], items[j] = items[j], items[i]
    items[low], items[j] = items[j], items[low]
    return j


def quick_sort(items, low, high, comes_before):
    if low < high:
        pivot_index = partition(items, low, high, comes_before)
        quick_sort(items, low, pivot_index - 1, comes_before)
        quick_sort(items, pivot_index + 1, high, comes_before)


def sorted_copy(items, comes_before):
    copy_of_items = items[:]
    quick_sort(copy_of_items, 0, len(copy_of_items) - 1, comes_before)
    return copy_of_items


def sort_by_priority(requests):
    return sorted_copy(requests, ranks_before)


def sort_by_registration(requests):
    return sorted_copy(requests, registered_before)


def shuffle(items):
    shuffled = items[:]
    for i in range(len(shuffled) - 1, 0, -1):
        j = random.randint(0, i)
        shuffled[i], shuffled[j] = shuffled[j], shuffled[i]
    return shuffled


def is_in_order(items, comes_before):
    for i in range(len(items) - 1):
        if comes_before(items[i + 1], items[i]):
            return False
    return True
