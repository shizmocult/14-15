class Дек:
    def __init__(self):
        self.початок = None
        self.кінець = None
        self.розмір = 0

    def push_front(self, n):
        новий = [n, None, self.початок]

        if self.початок is None:
            self.кінець = новий
        else:
            self.початок[1] = новий

        self.початок = новий
        self.розмір += 1

    def push_back(self, n):
        новий = [n, self.кінець, None]

        if self.кінець is None:
            self.початок = новий
        else:
            self.кінець[2] = новий

        self.кінець = новий
        self.розмір += 1

    def pop_front(self):
        if self.початок is None:
            return "error"

        результат = self.початок[0]
        self.початок = self.початок[2]
        self.розмір -= 1

        if self.початок is None:
            self.кінець = None
        else:
            self.початок[1] = None

        return результат

    def pop_back(self):
        if self.кінець is None:
            return "error"

        результат = self.кінець[0]
        self.кінець = self.кінець[1]
        self.розмір -= 1

        if self.кінець is None:
            self.початок = None
        else:
            self.кінець[2] = None

        return результат

    def front(self):
        if self.початок is None:
            return "error"
        return self.початок[0]

    def back(self):
        if self.кінець is None:
            return "error"
        return self.кінець[0]

    def size(self):
        return self.розмір

    def clear(self):
        self.початок = None
        self.кінець = None
        self.розмір = 0


дек = Дек()

while True:
    команда = input().split()

    if команда[0] == "push_front":
        дек.push_front(int(команда[1]))
        print("ok")

    elif команда[0] == "push_back":
        дек.push_back(int(команда[1]))
        print("ok")

    elif команда[0] == "pop_front":
        print(дек.pop_front())

    elif команда[0] == "pop_back":
        print(дек.pop_back())

    elif команда[0] == "front":
        print(дек.front())

    elif команда[0] == "back":
        print(дек.back())

    elif команда[0] == "size":
        print(дек.size())

    elif команда[0] == "clear":
        дек.clear()
        print("ok")

    elif команда[0] == "exit":
        print("bye")
        break