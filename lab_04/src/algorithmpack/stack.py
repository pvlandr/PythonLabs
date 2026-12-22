from dataclasses import dataclass


@dataclass
class StackNode[T]:
    value: T
    next: any

class Stack[T]:
    top: StackNode[T]

    def __init__(self):
        self.top = None

    def push(self, element: T):
        node: StackNode[T] = StackNode(element, self.top)
        self.top = node

    def pop(self) -> T:
        if(self.top == None):
            raise IndexError("Попытка извлечения элемента из пустого стека.")

        node = self.top
        self.top = node.next
        return node.value

    def peek(self) -> T:
        if(self.top == None):
            raise IndexError("Попытка просмотра верхнего элемента пустого стека.")

        return self.top.value

    def __len__(self) -> int:
        l = 0
        curr: StackNode[T] = self.top
        while(curr != None):
            l += 1
            curr = curr.next

        return l

    def __bool__(self) -> bool:
        return self.top != None