"""A merry two bucket problem solving module."""


from __future__ import annotations
from typing import Literal, NamedTuple
from collections import deque


BucketCapacity = int
BucketTag = Literal["one", "two"]
State = tuple[int, int]


class Result(NamedTuple):
    steps_to_complete: int
    complete_at_bucket: BucketTag
    other_bucket_capacity: BucketCapacity


def measure(
    bucket_one: BucketCapacity,
    bucket_two: BucketCapacity,
    goal: BucketCapacity,
    start_bucket: BucketTag,
) -> Result:
    """Find the minimum number of actions needed to measure the water in bucket goal."""

    if bucket_one <= 0 or bucket_two <= 0:
        raise ValueError("bucket capacity must be greater than 0")

    if goal <= 0:
        raise ValueError("goal must be greater than 0")

    if goal > max(bucket_one, bucket_two):
        raise ValueError("goal impossible to reach")

    if start_bucket not in {"one", "two"}:
        raise ValueError("invalid start bucket")

    result = _measure(
        bucket_one if start_bucket == "one" else 0,
        bucket_two if start_bucket == "two" else 0,
        bucket_one,
        bucket_two,
        goal,
        start_bucket,
    )

    if result is None:
        raise ValueError("not possible to reach the goal")

    return result


def _measure(
    bucket_one: int,
    bucket_two: int,
    capacity_one: int,
    capacity_two: int,
    goal: int,
    start_bucket: BucketTag,
) -> Result | None:
    """Find a shortest valid solution using breadth-first search on implicit state graph formed by two buckets."""

    start = (bucket_one, bucket_two)
    queue = deque([(start, 1)])
    seen = {start}

    while queue:
        (one, two), steps = queue.popleft()

        if goal in {one, two}:
            return Result(
                steps_to_complete=steps,
                complete_at_bucket="one" if one == goal else "two",
                other_bucket_capacity=two if one == goal else one,
            )

        next_states = [
            # pour:
            pour(one, two, capacity_one, capacity_two),
            pour(one, two, capacity_one, capacity_two, reverse=True),

            # fill:
            (capacity_one, two),
            (one, capacity_two),

            # empty:
            (0, two),
            (one, 0),
        ]

        for state in next_states:
            if state is None or state in seen:
                continue

            next_one, next_two = state

            if start_bucket == "one" and next_one == 0 and next_two == capacity_two:
                continue

            if start_bucket == "two" and next_two == 0 and next_one == capacity_one:
                continue

            queue.append((state, steps + 1))
            seen.add(state)

    return None


def pour(
    bucket_one: int,
    bucket_two: int,
    capacity_one: int,
    capacity_two: int,
    reverse: bool = False,
) -> State | None:
    """Pour water between buckets until the source is empty or destination full."""

    if reverse:
        room = capacity_one - bucket_one
        if room <= 0 or bucket_two <= 0:
            return None
        amount = min(bucket_two, room)
        bucket_one, bucket_two = bucket_one + amount, bucket_two - amount

    else:
        room = capacity_two - bucket_two
        if room <= 0 or bucket_one <= 0:
            return None
        amount = min(bucket_one, room)
        bucket_one, bucket_two = bucket_one - amount, bucket_two + amount

    return bucket_one, bucket_two