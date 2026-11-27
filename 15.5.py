class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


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
        елементи = []

        while поточний is not None:
            елементи.append(str(поточний.data))
            поточний = поточний.next

        print(" ".join(елементи))

    def PrintReverse(self):
        def вивести(вузол):
            if вузол is None:
                return

            вивести(вузол.next)
            print(вузол.data, end=" ")

        вивести(self.head)
        print()


n = int(input())
числа = list(map(int, input().split()))

список = List()

for число in числа:
    список.addToTail(число)

список.Print()
список.PrintReverse()