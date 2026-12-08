
from collections import deque
from math import gcd


def measure(bucket_one, bucket_two, goal, start_bucket):
    if start_bucket not in ("one", "two"):
        raise ValueError("Start bucket must be 'one' or 'two'")

    if goal <= 0 or goal > max(bucket_one, bucket_two):
        raise ValueError("Invalid goal")

    if goal % gcd(bucket_one, bucket_two) != 0:
        raise ValueError("Goal cannot be measured with these buckets")

    if start_bucket == "one":
        start = (bucket_one, 0)
    else:
        start = (0, bucket_two)

    queue = deque([(start[0], start[1], 1)])
    visited = {start}

    while queue:
        a, b, moves = queue.popleft()

        if a == goal:
            return (moves, "one", b)

        if b == goal:
            return (moves, "two", a)

        states = [
            (bucket_one, b),
            (a, bucket_two),
            (0, b),
            (a, 0),
        ]

        pour = min(a, bucket_two - b)
        states.append((a - pour, b + pour))

        pour = min(b, bucket_one - a)
        states.append((a + pour, b - pour))

        for next_a, next_b in states:
            if start_bucket == "one":
                if next_a == 0 and next_b == bucket_two:
                    continue
            else:
                if next_b == 0 and next_a == bucket_one:
                    continue

            state = (next_a, next_b)

            if state not in visited:
                visited.add(state)
                queue.append((next_a, next_b, moves + 1))

    raise ValueError("No solution possible")
