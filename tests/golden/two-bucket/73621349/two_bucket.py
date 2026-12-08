
from collections import deque
from math import gcd


def measure(bucket_one, bucket_two, goal, start_bucket):

    # Validate the starting bucket
    if start_bucket not in ("one", "two"):
        raise ValueError("Invalid start bucket.")

    # Check whether the goal is possible
    if goal > max(bucket_one, bucket_two):
        raise ValueError("Goal is impossible.")

    if goal == 0:
        return (0, start_bucket, 0)

    if goal % gcd(bucket_one, bucket_two) != 0:
        raise ValueError("Goal is impossible.")

    # Set starting bucket and its capacity
    if start_bucket == "one":
        start = (bucket_one, 0)
    else:
        start = (0, bucket_two)

    # Queue stores: (bucket_one_amount, bucket_two_amount, moves)
    queue = deque([(start[0], start[1], 1)])

    visited = {start}

    while queue:

        a, b, moves = queue.popleft()

        # Check whether the goal has been reached
        if a == goal:
            return (moves, "one", b)

        if b == goal:
            return (moves, "two", a)

        # Generate all possible actions

        states = []

        # Fill bucket one
        states.append((bucket_one, b))

        # Fill bucket two
        states.append((a, bucket_two))

        # Empty bucket one
        states.append((0, b))

        # Empty bucket two
        states.append((a, 0))

        # Pour bucket one into bucket two
        pour = min(a, bucket_two - b)
        states.append((a - pour, b + pour))

        # Pour bucket two into bucket one
        pour = min(b, bucket_one - a)
        states.append((a + pour, b - pour))

        for new_a, new_b in states:

            state = (new_a, new_b)

            # Do not repeat an already visited state
            if state in visited:
                continue

            # Do not leave the starting bucket empty
            # while the other bucket is full
            if start_bucket == "one":
                if new_a == 0 and new_b == bucket_two:
                    continue
            else:
                if new_b == 0 and new_a == bucket_one:
                    continue

            visited.add(state)
            queue.append((new_a, new_b, moves + 1))

    raise ValueError("Goal is impossible.")
