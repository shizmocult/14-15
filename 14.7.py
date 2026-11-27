from collections import deque

n = int(input())
перший = deque(map(int, input().split()))
другий = deque(map(int, input().split()))

ходи = 0

while перший and другий and ходи < 10 ** 6:
    карта_першого = перший.popleft()
    карта_другого = другий.popleft()

    if (карта_першого == 0 and карта_другого == n - 1) or (
        карта_першого > карта_другого
        and not (карта_першого == n - 1 and карта_другого == 0)
    ):
        перший.append(карта_першого)
        перший.append(карта_другого)
    else:
        другий.append(карта_першого)
        другий.append(карта_другого)

    ходи += 1

if перший:
    print("first", ходи)
elif другий:
    print("second", ходи)
else:
    print("draw")