import math
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

Point = Tuple[int, int]

@dataclass
class Node:
    x: int
    y: int
    parent: Optional['Node']
    g: int
    h: int

    @property
    def f(self) -> int:
        return self.g + self.h


class AIController:
    def __init__(self) -> None:
        self.last_search_frontier: List[Point] = []

    def _is_valid(self, grid: List[List[int]], x: int, y: int) -> bool:
        rows = len(grid)
        cols = len(grid[0]) if rows else 0
        return 0 <= x < cols and 0 <= y < rows and grid[y][x] == 0

    def _heuristic(self, x1: int, y1: int, x2: int, y2: int) -> int:
        return abs(x1 - x2) + abs(y1 - y2)

    def find_path(self, grid: List[List[int]], start: Point, end: Point) -> Optional[List[Point]]:
        self.last_search_frontier = []
        if start == end:
            return [start]

        open_list: List[Node] = []
        closed_set: set[str] = set()

        start_node = Node(start[0], start[1], None, 0, self._heuristic(start[0], start[1], end[0], end[1]))
        open_list.append(start_node)

        while open_list:
            open_list.sort(key=lambda n: n.f)
            current = open_list.pop(0)
            key = f"{current.x},{current.y}"
            closed_set.add(key)
            self.last_search_frontier.append((current.x, current.y))

            if (current.x, current.y) == end:
                path: List[Point] = []
                node = current
                while node is not None:
                    path.append((node.x, node.y))
                    node = node.parent
                return list(reversed(path))

            for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
                nx, ny = current.x + dx, current.y + dy
                if not self._is_valid(grid, nx, ny):
                    continue

                neighbor_key = f"{nx},{ny}"
                if neighbor_key in closed_set:
                    continue

                g_score = current.g + 1
                h_score = self._heuristic(nx, ny, end[0], end[1])
                neighbor = Node(nx, ny, current, g_score, h_score)

                existing = next((node for node in open_list if node.x == nx and node.y == ny), None)
                if existing:
                    if g_score < existing.g:
                        existing.g = g_score
                        existing.parent = current
                else:
                    open_list.append(neighbor)

        return None

    def decide_next_action(self, state: Dict[str, Any], weights: Dict[str, float]) -> Dict[str, Any]:
        robot_pos = state['robotPos']
        battery = state['battery']
        max_battery = state['maxBattery']
        cargo = state['cargo']
        max_cargo = state['maxCargo']
        grid = state['grid']
        trash_list = state['trashList']
        charging_pad = state['chargingPad']
        recycling_station = state['recyclingStation']
        unlocked_hazardous = state['unlockedHazardous']

        w_battery = weights['wBattery']
        w_clean = weights['wClean']
        w_sort = weights['wSort']

        def dist(p1: Point, p2: Point) -> int:
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        dist_to_charge = dist(robot_pos, (charging_pad['x'], charging_pad['y']))
        dist_to_dump = dist(robot_pos, (recycling_station['x'], recycling_station['y']))
        battery_pct = battery / max_battery if max_battery else 0.0

        empty_battery_pct = 1.0 - battery_pct
        charge_score = empty_battery_pct * w_battery * 15.0
        if battery_pct <= 0.25:
            charge_score += 100.0
        if battery_pct <= 0.1:
            charge_score += 500.0
        charge_score -= dist_to_charge * 0.15

        cargo_pct = len(cargo) / max_cargo if max_cargo else 0.0
        dump_score = cargo_pct * w_sort * 18.0
        if len(cargo) == max_cargo:
            dump_score += 200.0
        dump_score -= dist_to_dump * 0.2

        best_trash = None
        best_trash_score = float('-inf')
        if len(cargo) < max_cargo:
            for trash in trash_list:
                if trash['type'] == 'hazardous' and not unlocked_hazardous:
                    continue
                trash_point = (trash['x'], trash['y'])
                trash_dist = dist(robot_pos, trash_point)
                base_val = 10
                if trash['type'] == 'paper':
                    base_val = 6
                elif trash['type'] == 'organic':
                    base_val = 8
                elif trash['type'] == 'plastic':
                    base_val = 12
                elif trash['type'] == 'electronic':
                    base_val = 18
                elif trash['type'] == 'hazardous':
                    base_val = 28

                battery_dampener = battery_pct * 2 if battery_pct < 0.35 else 1.0
                score = (base_val * w_clean * 1.5 * battery_dampener) / (trash_dist + 1.2)

                if any(item['type'] == trash['type'] for item in cargo):
                    score += 1.0

                if score > best_trash_score:
                    best_trash_score = score
                    best_trash = trash

        decisions = [
            {'type': 'charge', 'score': charge_score, 'target': (charging_pad['x'], charging_pad['y'])},
            {'type': 'dump', 'score': dump_score, 'target': (recycling_station['x'], recycling_station['y'])}
        ]

        if best_trash is not None:
            decisions.append({
                'type': 'trash',
                'score': best_trash_score,
                'target': (best_trash['x'], best_trash['y']),
                'data': best_trash
            })

        decisions.sort(key=lambda item: item['score'], reverse=True)
        return decisions[0]


ai_controller = AIController()
