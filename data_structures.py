class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Waitlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def enqueue(self, item):
        node = Node(item)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        item = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return item

    def peek(self):
        if self.is_empty():
            return None
        return self.head.data

    def to_list(self):
        items = []
        current = self.head
        while current is not None:
            items.append(current.data)
            current = current.next
        return items

    def position_of(self, student_id):
        position = 1
        current = self.head
        while current is not None:
            if current.data.student_id == student_id:
                return position
            position += 1
            current = current.next
        return -1

    def remove(self, student_id):
        previous = None
        current = self.head
        while current is not None:
            if current.data.student_id == student_id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                self._size -= 1
                return current.data
            previous = current
            current = current.next
        return None

    def clear(self):
        self.head = None
        self.tail = None
        self._size = 0

    def __str__(self):
        names = []
        current = self.head
        while current is not None:
            names.append(str(current.data.student_id))
            current = current.next
        if len(names) == 0:
            return "(empty waitlist)"
        return "FRONT [" + ", ".join(names) + "] BACK"


class ActionHistory:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def push(self, action):
        node = Node(action)
        node.next = self.head
        self.head = node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        action = self.head.data
        self.head = self.head.next
        self._size -= 1
        return action

    def peek(self):
        if self.is_empty():
            return None
        return self.head.data

    def __str__(self):
        labels = []
        current = self.head
        while current is not None:
            labels.append(current.data["label"])
            current = current.next
        if len(labels) == 0:
            return "(no actions yet)"
        return "LATEST -> " + " -> ".join(labels)
