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

    def Print(self):
        поточний = self.head

        while поточний is not None:
            print(поточний.data, end=" ")
            поточний = поточний.next

        print()

    def PrintReverse(self):
        def вивести(вузол):
            if вузол is None:
                return

            вивести(вузол.next)
            print(вузол.data, end=" ")

        вивести(self.head)
        print()


n = int(input())
числа = map(int, input().split())

список = List()

for число in числа:
    список.addToTail(число)

список.Print()
список.PrintReverse()