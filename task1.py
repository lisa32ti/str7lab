class BinaryTree:
    def __init__(self, rootObj):
        self.key = rootObj
        self.leftChild = None
        self.rightChild = None

    def insertLeft(self, newNode):
        if self.leftChild is None:
            self.leftChild = BinaryTree(newNode)
        else:
            t = BinaryTree(newNode)
            t.leftChild = self.leftChild
            self.leftChild = t

    def insertRight(self, newNode):
        if self.rightChild is None:
            self.rightChild = BinaryTree(newNode)
        else:
            t = BinaryTree(newNode)
            t.rightChild = self.rightChild
            self.rightChild = t

    def getLeftChild(self):
        return self.leftChild

    def getRightChild(self):
        return self.rightChild

    def setRootVal(self, obj):
        self.key = obj

    def getRootVal(self):
        return self.key


#  a) buildParseTree
def buildParseTree(fpexp):
    tokens = fpexp.split()
    pos = 0

    def parse():
        nonlocal pos
        token = tokens[pos]
        pos += 1

        if token in ('и', 'или'):
            node = BinaryTree(token)
            node.leftChild = parse()
            node.rightChild = parse()
            return node
        elif token == 'не':
            node = BinaryTree(token)
            node.leftChild = parse()
            return node
        elif token in ('истина', 'ложь'):
            return BinaryTree(token)
        else:
            raise ValueError("Неизвестный токен: " + token)

    tree = parse()
    if pos != len(tokens):
        raise ValueError("Лишние токены во входной строке")
    return tree


#  a) evaluate
def evaluate(parseTree):
    opers = {
        'и':   lambda a, b: a and b,
        'или': lambda a, b: a or b,
        'не':  lambda a: not a,
    }

    leftC = parseTree.getLeftChild()
    rightC = parseTree.getRightChild()
    op = parseTree.getRootVal()

    if op in ('и', 'или'):
        return opers[op](evaluate(leftC), evaluate(rightC))
    elif op == 'не':
        return opers['не'](evaluate(leftC))
    else:                            
        return op == 'истина'


#  b) printexp
def printexp(tree):
    if tree is None:
        return ''
    op = tree.getRootVal()
    left = printexp(tree.getLeftChild())
    right = printexp(tree.getRightChild())

    if op == 'не':
        return f"не {left}"
    elif op in ('и', 'или'):
        return f"({left} {op} {right})"
    else:
        return op


if __name__ == "__main__":
    examples = [
        "или и истина ложь не ложь",   
        "и истина или ложь не ложь",  
        "не и истина ложь",    
        "или не ложь не истина", 
    ]

    for expr in examples:
        tree = buildParseTree(expr)
        print("Вход :", expr)
        print("Печать:", printexp(tree))
        print("Знач. :", evaluate(tree))
        print("-" * 50)