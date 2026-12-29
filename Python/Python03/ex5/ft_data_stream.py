#!/usr/bin/env python3

import random
import typing

PLAYERS: list[str] = ["alice", "bob", "charlie", "dylan"]
ACTIONS: list[str] = [
    "run", "eat", "sleep", "grab", "move", "climb", "swim", "use", "release",
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    """Yield random (name, action) events forever."""
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))


def consume_event(
    events: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    """Remove random events from the list and yield them until it is empty."""
    while len(events) > 0:
        index = random.randrange(len(events))
        yield events.pop(index)


def ft_data_stream() -> None:
    """Show 1000 events, then build and consume a list of 10 events."""
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} did action {action}")

    events: list[tuple[str, str]] = []
    for i in range(10):
        events.append(next(stream))
    print(f"Built list of 10 events: {events}")

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    ft_data_stream()
