from dataclasses import dataclass
from typing import Optional, Dict, List
import itertools
import argparse

@dataclass
class Request:
    id: int
    floor: int
    direction: Optional[str] = None

class Elevator:
    def __init__(self, min_floor: int = 0, max_floor: int = 10, start_floor: int = 0):
        assert min_floor <= start_floor <= max_floor
        self.min_floor = min_floor
        self.max_floor = max_floor
        self.floor = start_floor

        self._ids = 1
        self._requests: Dict[int, Request] = {}

    def _check_floor(self, floor: int) -> None:
        if not (self.min_floor <= floor <= self.max_floor):
            raise ValueError(f"floor {floor} is out of range [{self.min_floor}, {self.max_floor}]")

    def _check_direction(self, direction: Optional[str]) -> None:
        if direction not in (None, "up", "down"):
            raise ValueError(f"direction must be 'up', 'down' or 'None'")

    def create_request(self, floor: int, direction: Optional[str] = None) -> Request:
        self._check_direction(direction)
        self._check_floor(floor)
        request = Request(self._ids, floor, direction)
        self._requests[self._ids] = request
        self._ids += 1
        return request

    def get_request(self, recid: int) -> Request:
        return self._requests[recid]

    def list_requests(self, sort_by: str = "id") -> List[Request]:
        items = list(self._requests.values())
        if sort_by == "floor":
            items.sort(key=lambda r: r.floor)
        elif sort_by == "direction":
            items.sort(key=lambda r: r.direction)
        else:
            items.sort(key=lambda r: r.id)
        return items

    def update_request(self, recid: int, floor: Optional[int]=None, direction: Optional[str]=None) -> Request:
        req = self._requests[recid]
        if floor is None and direction is None:
            raise ValueError("nothing to update")
        if floor is not None:
            self._check_floor(floor)
            req.floor = floor
        if direction is not None:
            self._check_direction(direction)
            req.direction = direction
        return req

    def delete_request(self, recid: int) -> None:
        del self._requests[recid]


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="elevator", description="Elevator request CRUD")
    p.add_argument("--min-floor", type=int, default=0, help="minimum floor")
    p.add_argument("--max-floor", type=int, default=10, help="maximum floor")
    p.add_argument("--start-floor", type=int, default=0, help="starting floor")
    sub =p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("add", help="create a request")
    sp.add_argument("-f", "--floor", type = int, required=True, help="floor number")
    sp.add_argument("-d", "--direction", type=str, choices=["up", "down"], help="direction")
    sp.set_defaults(func=cmd_add)

    sp = sub.add_parser("get", help="get a request by id")
    sp.add_argument("-i", "--id", type=int, required=True, help="request id")
    sp.set_defaults(func=cmd_get)

    sp = sub.add_parser("list", help="list all requests")
    sp.add_argument("-s", "--sort-by", type=str, choices=["id", "floor", "direction"], default="id", help="sort by field")
    sp.set_defaults(func=cmd_list)

    sp = sub.add_parser("update", help="update a request by id")
    sp.add_argument("-i", "--id", type=int, required=True, help="request id")
    sp.add_argument("-f", "--floor", type=int, help="new floor number")
    sp.add_argument("-d", "--direction", type=str, choices=["up", "down"], help="new direction")
    sp.set_defaults(func=cmd_update)

    sp = sub.add_parser("delete", help="delete a request by id")
    sp.add_argument("-i", "--id", type=int, required=True, help="request id")
    sp.set_defaults(func=cmd_delete)
    return p


def cmd_add(args, el: Elevator):
    req = el.create_request(args.floor, args.direction)
    print(f"Created: {req}")


def cmd_get(args, el: Elevator):
    req = el.get_request(args.id)
    print(req)


def cmd_list(args, el: Elevator):
    reqs = el.list_requests(args.sort_by)
    for r in reqs:
        print(r)


def cmd_update(args, el: Elevator):
    req = el.update_request(args.id, args.floor, args.direction)
    print(f"Updated: {req}")


def cmd_delete(args, el: Elevator):
    el.delete_request(args.id)
    print(f"Deleted request {args.id}")


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    el = Elevator(args.min_floor, args.max_floor, args.start_floor)
    args.func(args, el)


if __name__ == "__main__":
    raise SystemExit(main())