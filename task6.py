class BinaryHeap:
    def __init__(self):
        self.heap_list = [None]
        self.current_size = 0

    def insert(self, k):
        self.heap_list.append(k)
        self.current_size += 1
        self._percolate_up(self.current_size)

    def del_min(self):
        if self.current_size == 0:
            return None
        retval = self.heap_list[1]
        self.heap_list[1] = self.heap_list[self.current_size]
        self.heap_list.pop()
        self.current_size -= 1
        self._percolate_down(1)
        return retval

    def build_heap(self, a_list):
        i = len(a_list) // 2
        self.current_size = len(a_list)
        self.heap_list = [None] + a_list[:]
        while i > 0:
            self._percolate_down(i)
            i -= 1

    def is_empty(self):
        return self.current_size == 0

    def __len__(self):
        return self.current_size

    def _percolate_up(self, i):
        while i // 2 > 0:
            parent = i // 2
            if self.heap_list[i] < self.heap_list[parent]:
                self.heap_list[i], self.heap_list[parent] = (
                    self.heap_list[parent],
                    self.heap_list[i],
                )
            i = parent

    def _percolate_down(self, i):
        while i * 2 <= self.current_size:
            left = i * 2
            right = i * 2 + 1
            smallest = left
            if (
                right <= self.current_size
                and self.heap_list[right] < self.heap_list[left]
            ):
                smallest = right
            if self.heap_list[i] > self.heap_list[smallest]:
                self.heap_list[i], self.heap_list[smallest] = (
                    self.heap_list[smallest],
                    self.heap_list[i],
                )
            i = smallest


class PriorityQueue:

    def __init__(self):
        self._heap = BinaryHeap()

    def enqueue(self, priority, value):
        self._heap.insert((priority, value))

    def dequeue(self):
        item = self._heap.del_min()
        if item is None:
            return None
        priority, value = item
        return value

    def peek(self):
        if self.is_empty():
            return None
        priority, value = self._heap.heap_list[1]
        return value

    def is_empty(self):
        return self._heap.is_empty()

    def __len__(self):
        return len(self._heap)

    def __repr__(self):
        return f"PriorityQueue({self._heap.heap_list[1:]})"


if __name__ == "__main__":
    pq = PriorityQueue()

    pq.enqueue(3, "сходить в магазин")
    pq.enqueue(1, "сдать экзамен")      
    pq.enqueue(5, "полить цветы")
    pq.enqueue(2, "позвонить маме")
    pq.enqueue(4, "прочитать книгу")

    print("Размер очереди:", len(pq))
    print("Первый в очереди:", pq.peek())

    print("\nПорядок извлечения:")
    while not pq.is_empty():
        print(" ->", pq.dequeue())