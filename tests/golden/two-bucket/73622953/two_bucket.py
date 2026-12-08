from collections import deque
from math import gcd


def measure(bucket_one, bucket_two, goal, start_bucket):
    if start_bucket not in ("one", "two"):
        raise ValueError("Invalid starting bucket")

    if bucket_one <= 0 or bucket_two <= 0:
        raise ValueError("Bucket sizes must be positive")

    if goal <= 0 or goal > max(bucket_one, bucket_two):
        raise ValueError("Goal cannot be measured")

    if goal % gcd(bucket_one, bucket_two) != 0:
        raise ValueError("Goal cannot be measured")

    if start_bucket == "one":
        start = (bucket_one, 0)
        forbidden = (0, bucket_two)
    else:
        start = (0, bucket_two)
        forbidden = (bucket_one, 0)

    queue = deque([(start, 1)])
    visited = {start}

    while queue:
        (a, b), moves = queue.popleft()

        if a == goal:
            return (moves, "one", b)

        if b == goal:
            return (moves, "two", a)

        # Pour bucket one into bucket two
        transfer = min(a, bucket_two - b)
        pour_one_to_two = (a - transfer, b + transfer)

        # Pour bucket two into bucket one
        transfer = min(b, bucket_one - a)
        pour_two_to_one = (a + transfer, b - transfer)

        next_states = [
            (bucket_one, b),
            (a, bucket_two),
            (0, b),
            (a, 0),
            pour_one_to_two,
            pour_two_to_one
        ]

        for state in next_states:
            if state == forbidden:
                continue

            if state not in visited:
                visited.add(state)
                queue.append((state, moves + 1))

    raise ValueError("Goal cannot be measured")