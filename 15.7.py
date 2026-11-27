class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class List:
    def __init__(self):
        self.head = None
        self.tail = None

    def addToTail(self, val):
        новий = Node(val)

        if self.head is None:
            self.head = новий
            self.tail = новий
        else:
            self.tail.next = новий
            self.tail = новий

    def ReorderList(self):
        if self.head is None or self.head.next is None:
            return

        повільний = self.head
        швидкий = self.head

        while швидкий.next is not None and швидкий.next.next is not None:
            повільний = повільний.next
            швидкий = швидкий.next.next

        друга = повільний.next
        повільний.next = None

        попередній = None
        поточний = друга

        while поточний is not None:
            наступний = поточний.next
            поточний.next = попередній
            попередній = поточний
            поточний = наступний

        перша = self.head
        друга = попередній

        while друга is not None:
            наступна_перша = перша.next
            наступна_друга = друга.next

            перша.next = друга
            друга.next = наступна_перша

            перша = наступна_перша
            друга = наступна_друга

        self.tail = перша

    def Print(self):
        поточний = self.head

        while поточний is not None:
            print(поточний.data, end=" ")
            поточний = поточний.next

        print()


n = int(input())
числа = map(int, input().split())

список = List()

for число in числа:
    список.addToTail(число)

список.ReorderList()
список.Print()