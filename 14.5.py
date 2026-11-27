class Черга:
    def __init__(self):
        self.початок = None
        self.кінець = None
        self.розмір = 0

    def push(self, n):
        новий = [n, None]

        if self.кінець is None:
            self.початок = новий
        else:
            self.кінець[1] = новий

        self.кінець = новий
        self.розмір += 1

    def pop(self):
        if self.початок is None:
            return "error"

        результат = self.початок[0]
        self.початок = self.початок[1]
        self.розмір -= 1

        if self.початок is None:
            self.кінець = None

        return результат

    def front(self):
        if self.початок is None:
            return "error"

        return self.початок[0]

    def size(self):
        return self.розмір

    def clear(self):
        self.початок = None
        self.кінець = None
        self.розмір = 0


черга = Черга()

while True:
    команда = input().split()

    if команда[0] == "push":
        черга.push(int(команда[1]))
        print("ok")

    elif команда[0] == "pop":
        print(черга.pop())

    elif команда[0] == "front":
        print(черга.front())

    elif команда[0] == "size":
        print(черга.size())

    elif команда[0] == "clear":
        черга.clear()
        print("ok")

    elif команда[0] == "exit":
        print("bye")
        break