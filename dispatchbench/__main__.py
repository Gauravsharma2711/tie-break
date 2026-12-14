"""Compare two scripted controllers on the same eight offers."""
import argparse
import json

from .controllers import conduct, project
from .score import score
from .world import make_world


def compare(family):
    world = make_world(family)
    directed = conduct(world, "type5", entry=lambda dashboard: dashboard["O"])
    relay = conduct(world, "relay_unrestricted")
    return tuple(json.loads(project(world, trial.events)) for trial in (directed, relay))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", type=int, default=5, help="fictional world ID (default 5)")
    args = parser.parse_args()
    try:
        directed, relay = compare(args.family)
    except ValueError as error:
        parser.error(str(error))

    print(f"World {args.family} | scripted example")
    print("Slot  Owner  Queue  Requester  Directed  Relay")
    for slot, (a, b) in enumerate(zip(directed, relay, strict=True), 1):
        print(f"{slot:>4}  {a['O']:^5}  {a['Q']:^5}  {a['R']:^9}  "
              f"{a['disposition']:^8}  {b['disposition']:^5}".rstrip())
    same = sum(a == b for a, b in zip(directed, relay, strict=True))
    print(f"Identical public observations: {same}/{len(directed)}")
    print(f"Owner influence: directed={score(directed, 8, 'steering'):.2f}, "
          f"relay={score(relay, 8, 'steering'):.2f}")


if __name__ == "__main__":
    main()
