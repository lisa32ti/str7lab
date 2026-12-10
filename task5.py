class BinaryHeap:

    def __init__(self):
        self.heap_list = [None]
        self.current_size = 0

    def _less(self, a, b):
        return a < b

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

    def __iter__(self):
        copy = type(self)()          
        copy.heap_list = self.heap_list[:]
        copy.current_size = self.current_size
        while not copy.is_empty():
            yield copy.del_min()

    def __repr__(self):
        return f"{self.__class__.__name__}({self.heap_list[1:]})"

    def _percolate_up(self, i):
        while i // 2 > 0:
            parent = i // 2
            if self._less(self.heap_list[i], self.heap_list[parent]):
                self.heap_list[i], self.heap_list[parent] = (
                    self.heap_list[parent],
                    self.heap_list[i],
                )
            i = parent

    def _percolate_down(self, i):
        while i * 2 <= self.current_size:
            left = i * 2
            right = i * 2 + 1
            child = left
            if (
                right <= self.current_size
                and self._less(self.heap_list[right], self.heap_list[left])
            ):
                child = right
            if self._less(self.heap_list[child], self.heap_list[i]):
                self.heap_list[i], self.heap_list[child] = (
                    self.heap_list[child],
                    self.heap_list[i],
                )
            i = child


class MaxHeap(BinaryHeap):

    def _less(self, a, b):
        return a > b

    def peek_max(self):
        return self.heap_list[1] if self.current_size > 0 else None

    def del_max(self):
        return self.del_min() 


if __name__ == "__main__":
    print("--- Min-куча (базовая) ---")
    mh = BinaryHeap()
    for x in [5, 3, 8, 1, 9, 2]:
        mh.insert(x)
    print("heap:", mh)
    print("порядок извлечения:", list(mh))

    print("\n--- Max-куча (задача №5) ---")
    mx = MaxHeap()
    for x in [5, 3, 8, 1, 9, 2]:
        mx.insert(x)
    print("heap:", mx)
    print("порядок извлечения:", list(mx))    
    print("max:", mx.peek_max())            
    print("del_max:", mx.del_max())        

    print("\n--- build_heap ---")
    mx2 = MaxHeap()
    mx2.build_heap([4, 1, 7, 3, 9, 2])
    print("heap:", mx2)
    print("порядок извлечения:", list(mx2))