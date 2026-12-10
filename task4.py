class BoundedBinaryHeap:

    def __init__(self, n):
        if n <= 0:
            raise ValueError("n должно быть положительным")
        self.n = n
        self.heap_list = [None] 

    def __len__(self):
        return len(self.heap_list) - 1

    def is_full(self):
        return len(self) >= self.n

    def peek_min(self):
        return self.heap_list[1] if len(self) > 0 else None

    def push(self, item):
        if not self.is_full():
            self.heap_list.append(item)
            self._percolate_up(len(self))
            return True

        if item > self.heap_list[1]:
            self.heap_list[1] = item
            self._percolate_down(1)
            return True
        return False 

    def pop_min(self):
        if len(self) == 0:
            return None
        if len(self) == 1:
            return self.heap_list.pop()

        root = self.heap_list[1]
        self.heap_list[1] = self.heap_list.pop()
        self._percolate_down(1)
        return root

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
        while i * 2 <= len(self):
            left = i * 2
            right = i * 2 + 1
            smallest = left
            if right <= len(self) and self.heap_list[right] < self.heap_list[left]:
                smallest = right
            if self.heap_list[i] > self.heap_list[smallest]:
                self.heap_list[i], self.heap_list[smallest] = (
                    self.heap_list[smallest],
                    self.heap_list[i],
                )
            i = smallest

    def get_sorted(self):
        return sorted(self.heap_list[1:])

    def __repr__(self):
        return f"BoundedBinaryHeap(n={self.n}, size={len(self)}, data={self.heap_list[1:]})"


if __name__ == "__main__":
    h = BoundedBinaryHeap(3)
    for x in [5, 1, 8, 2, 9, 3]:
        added = h.push(x)
        print(f"push({x:>2}) -> {added}; heap = {h.get_sorted()}")

    print("Итог (3 важнейших):", h.get_sorted())