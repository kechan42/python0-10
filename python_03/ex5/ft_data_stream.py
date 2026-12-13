import random
import typing

players = ["alice", "bob", "charlie", "dylan"]
actions = ["run",
           "eat",
           "sleep",
           "grab",
           "move",
           "climb",
           "swim",
           "release"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        pl_act_pair = (random.choice(players), random.choice(actions))
        yield pl_act_pair


def consume_event(events: list[tuple[str, str]]
                  ) -> typing.Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        rand_index = random.randint(0, len(events) - 1)
        yield events.pop(rand_index)


print("=== Game Data Stream Processor ===")

gen = gen_event()
for i in range(1000):
    event = next(gen)
    print(f"Event {i}: Player {event[0]}", end='')
    print(f" did action {event[1]}")

ten_events = []
for element in range(10):
    ten_events.append(next(gen))

print(f"Built list of 10 events: {ten_events}")

for event in consume_event(ten_events):
    print(f"Got event from list: {event}")
    print(f"Remains in list: {ten_events}")
