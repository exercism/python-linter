def measure(bucket_one, bucket_two, goal, start_bucket):
    pass


from collections import deque


def measure(bucket_one, bucket_two, goal, start_bucket):
    if goal > max(bucket_one, bucket_two):
        raise ValueError("goal is larger than both buckets")

    sizes = (bucket_one, bucket_two)

    if start_bucket == "one":
        start = (bucket_one, 0)
        forbidden = (0, bucket_two)  # starting bucket empty, other full
    elif start_bucket == "two":
        start = (0, bucket_two)
        forbidden = (bucket_one, 0)
    else:
        raise ValueError("start_bucket must be 'one' or 'two'")

    # Breadth-first search over (liters in one, liters in two) states.
    # The first fill of the starting bucket is action 1.
    queue = deque([(start, 1)])
    visited = {start}

    while queue:
        (one, two), actions = queue.popleft()

        if one == goal:
            return actions, "one", two
        if two == goal:
            return actions, "two", one

        pour_one_to_two = min(one, sizes[1] - two)
        pour_two_to_one = min(two, sizes[0] - one)

        moves = (
            (sizes[0], two),                              # fill one
            (one, sizes[1]),                              # fill two
            (0, two),                                     # empty one
            (one, 0),                                     # empty two
            (one - pour_one_to_two, two + pour_one_to_two),  # pour one -> two
            (one + pour_two_to_one, two - pour_two_to_one),  # pour two -> one
        )

        for state in moves:
            if state in visited or state == forbidden:
                continue
            visited.add(state)
            queue.append((state, actions + 1))

    raise ValueError("goal cannot be reached with these buckets")