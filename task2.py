class TreeNode:
    def __init__(self, key, val, left=None, right=None, parent=None):
        self.key = key
        self.payload = val
        self.leftChild = left
        self.rightChild = right
        self.parent = parent

    def hasLeftChild(self):
        return self.leftChild is not None

    def hasRightChild(self):
        return self.rightChild is not None

    def isLeftChild(self):
        return self.parent and self.parent.leftChild is self

    def isRightChild(self):
        return self.parent and self.parent.rightChild is self

    def isRoot(self):
        return not self.parent

    def isLeaf(self):
        return not (self.leftChild or self.rightChild)

    def hasAnyChildren(self):
        return self.leftChild or self.rightChild

    def hasBothChildren(self):
        return self.leftChild and self.rightChild

    def replaceNodeData(self, key, value, lc, rc):
        self.key = key
        self.payload = value
        self.leftChild = lc
        self.rightChild = rc
        if self.hasLeftChild():
            self.leftChild.parent = self
        if self.hasRightChild():
            self.rightChild.parent = self

    def findMin(self):
        current = self
        while current.hasLeftChild():
            current = current.leftChild
        return current

    def spliceOut(self):
        if self.isLeaf():
            if self.isLeftChild():
                self.parent.leftChild = None
            else:
                self.parent.rightChild = None
        elif self.hasAnyChildren():
            if self.hasLeftChild():
                if self.isLeftChild():
                    self.parent.leftChild = self.leftChild
                else:
                    self.parent.rightChild = self.leftChild
                self.leftChild.parent = self.parent
            else:
                if self.isLeftChild():
                    self.parent.leftChild = self.rightChild
                else:
                    self.parent.rightChild = self.rightChild
                self.rightChild.parent = self

    def __iter__(self):
        if self:
            if self.hasLeftChild():
                for elem in self.leftChild:
                    yield elem
            yield self.key
            if self.hasRightChild():
                for elem in self.rightChild:
                    yield elem


class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def length(self):
        return self.size

    def __len__(self):
        return self.size

    def __iter__(self):
        return self.root.__iter__()

    def put(self, key, val):
        if self.root:
            self._put(self.root, key, val)
        else:
            self.root = TreeNode(key, val)
            self.size = 1

    def _put(self, currentNode, key, val):
        if key == currentNode.key:
            currentNode.payload = val   
            return
        elif key < currentNode.key:
            if currentNode.hasLeftChild():
                self._put(currentNode.leftChild, key, val)
            else:
                currentNode.leftChild = TreeNode(key, val, parent=currentNode)
                self.size += 1
        else:
            if currentNode.hasRightChild():
                self._put(currentNode.rightChild, key, val)
            else:
                currentNode.rightChild = TreeNode(key, val, parent=currentNode)
                self.size += 1

    def __setitem__(self, k, v):
        self.put(k, v)

    def get(self, key):
        if self.root:
            res = self._get(key, self.root)
            if res:
                return res.payload
        return None

    def _get(self, key, currentNode):
        if not currentNode:
            return None
        if key == currentNode.key:
            return currentNode
        elif key < currentNode.key:
            return self._get(key, currentNode.leftChild)
        else:
            return self._get(key, currentNode.rightChild)

    def __getitem__(self, key):
        return self.get(key)

    def __contains__(self, key):
        return self._get(key, self.root) is not None

    def __delitem__(self, key):
        self.delete(key)

    def delete(self, key):
        if self.size > 1:
            nodeToRemove = self._get(key, self.root)
            if nodeToRemove:
                self.remove(nodeToRemove)
                self.size -= 1
            else:
                raise KeyError('Error, key not in tree')
        elif self.size == 1 and self.root.key == key:
            self.root = None
            self.size -= 1
        else:
            raise KeyError('Error, key not in tree')

    def remove(self, currentNode):
        if currentNode.isLeaf():
            if currentNode == currentNode.parent.leftChild:
                currentNode.parent.leftChild = None
            else:
                currentNode.parent.rightChild = None
        elif currentNode.hasBothChildren():
            succ = currentNode.rightChild.findMin()
            succ.spliceOut()
            currentNode.key = succ.key
            currentNode.payload = succ.payload
        else:
            if currentNode.hasLeftChild():
                if currentNode.isLeftChild():
                    currentNode.leftChild.parent = currentNode.parent
                    currentNode.parent.leftChild = currentNode.leftChild
                elif currentNode.isRightChild():
                    currentNode.leftChild.parent = currentNode.parent
                    currentNode.parent.rightChild = currentNode.leftChild
                else:
                    currentNode.replaceNodeData(
                        currentNode.leftChild.key,
                        currentNode.leftChild.payload,
                        currentNode.leftChild.leftChild,
                        currentNode.leftChild.rightChild,
                    )
            else:
                if currentNode.isLeftChild():
                    currentNode.rightChild.parent = currentNode.parent
                    currentNode.parent.leftChild = currentNode.rightChild
                elif currentNode.isRightChild():
                    currentNode.rightChild.parent = currentNode.parent
                    currentNode.parent.rightChild = currentNode.rightChild
                else:
                    currentNode.replaceNodeData(
                        currentNode.rightChild.key,
                        currentNode.rightChild.payload,
                        currentNode.rightChild.leftChild,
                        currentNode.rightChild.rightChild,
                    )


#  a) has_no_duplicates
def has_no_duplicates(tree):
    seen = set()

    def walk(node):
        if node is None:
            return True
        if not walk(node.leftChild):
            return False
        if node.key in seen:
            return False
        seen.add(node.key)
        return walk(node.rightChild)

    return walk(tree.root)


if __name__ == "__main__":
    print("Правильная BST (замена дубликатов)")
    bst = BinarySearchTree()
    for k, v in [(5, "a"), (3, "b"), (7, "c"), (5, "NEW")]:
        bst.put(k, v)

    print("Размер дерева:", len(bst))         
    print("Значение по ключу 5:", bst.get(5))  
    print("has_no_duplicates:", has_no_duplicates(bst)) 
    print("Ключи (in-order):", list(bst)) 

    print()
    print(" «Плохая» BST (старое поведение, дубликаты)")

    class BadBST(BinarySearchTree):
        def _put(self, cur, key, val):
            if key < cur.key:
                if cur.hasLeftChild():
                    self._put(cur.leftChild, key, val)
                else:
                    cur.leftChild = TreeNode(key, val, parent=cur)
                    self.size += 1
            else: 
                if cur.hasRightChild():
                    self._put(cur.rightChild, key, val)
                else:
                    cur.rightChild = TreeNode(key, val, parent=cur)
                    self.size += 1

    bad = BadBST()
    for k, v in [(5, "a"), (3, "b"), (7, "c"), (5, "dup")]:
        bad.put(k, v)

    print("Размер дерева:", len(bad))       
    print("has_no_duplicates:", has_no_duplicates(bad)) 