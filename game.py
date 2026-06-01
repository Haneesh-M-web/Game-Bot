import math
import random
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

import pygame

from ai import ai_controller
from audio import audio_controller

Point = Tuple[int, int]

TILE_SIZE = 40
GRID_COLS = 16
GRID_ROWS = 12
SCREEN_WIDTH = GRID_COLS * TILE_SIZE
SCREEN_HEIGHT = GRID_ROWS * TILE_SIZE + 140

WHITE = (235, 239, 245)
BLACK = (15, 23, 42)
GRAY = (30, 41, 59)
DARK_GRAY = (18, 26, 44)
GREEN = (16, 185, 129)
YELLOW = (251, 191, 36)
BLUE = (59, 130, 246)
PINK = (168, 85, 247)
RED = (239, 68, 68)
CYAN = (34, 211, 238)
ORANGE = (249, 115, 22)

LEVELS = [
    {
        'id': 1,
        'name': 'Cozy Living Room',
        'description': 'Clear up paper crumbs and plastic wraps after a quiet movie night.',
        'difficulty': 'Easy',
        'grid': [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,1,1,1,1,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,1,1,1,1,0,0,0,0,0,1],
            [1,0,0,0,0,0,1,1,1,1,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,1,1,1,1,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        ],
        'chargingPad': {'x': 2, 'y': 2},
        'recyclingStation': {'x': 13, 'y': 9},
        'solarZones': [],
        'trash': [
            {'x': 3, 'y': 7, 'type': 'paper'},
            {'x': 5, 'y': 4, 'type': 'plastic'},
            {'x': 10, 'y': 3, 'type': 'organic'},
            {'x': 11, 'y': 7, 'type': 'paper'},
            {'x': 13, 'y': 2, 'type': 'plastic'},
            {'x': 8, 'y': 10, 'type': 'organic'},
        ],
    },
    {
        'id': 2,
        'name': 'Sunny Kitchen',
        'description': 'Sunlight is streaming through the bay window!',
        'difficulty': 'Medium',
        'grid': [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,1,1,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,1,1,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,1,1,1,0,0,0,0,0,1,1,1,0,1],
            [1,0,0,1,1,1,0,0,0,0,0,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,1,1,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,1,1,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        ],
        'chargingPad': {'x': 13, 'y': 2},
        'recyclingStation': {'x': 2, 'y': 9},
        'solarZones': [
            {'xStart': 8, 'xEnd': 14, 'yStart': 1, 'yEnd': 5},
        ],
        'trash': [
            {'x': 3, 'y': 3, 'type': 'organic'},
            {'x': 5, 'y': 8, 'type': 'plastic'},
            {'x': 8, 'y': 2, 'type': 'paper'},
            {'x': 10, 'y': 7, 'type': 'electronic'},
            {'x': 13, 'y': 7, 'type': 'plastic'},
            {'x': 9, 'y': 10, 'type': 'electronic'},
            {'x': 13, 'y': 10, 'type': 'organic'},
            {'x': 2, 'y': 2, 'type': 'paper'},
        ],
    },
    {
        'id': 3,
        'name': 'Recycling Plaza',
        'description': 'An outdoor arena with complex pathways.',
        'difficulty': 'Medium-Hard',
        'grid': [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,0,0,1,1,1,0,0,1,1,0,0,1],
            [1,0,1,1,0,0,1,1,1,0,0,1,1,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,0,0,1,1,0,0,0,1,1,0,0,0,0,1],
            [1,0,0,0,1,1,0,0,0,1,1,0,0,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,0,1,1,0,0,1,1,1,0,0,1,1,0,0,1],
            [1,0,1,1,0,0,1,1,1,0,0,1,1,0,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        ],
        'chargingPad': {'x': 2, 'y': 5},
        'recyclingStation': {'x': 13, 'y': 5},
        'solarZones': [
            {'xStart': 1, 'xEnd': 14, 'yStart': 1, 'yEnd': 4},
        ],
        'trash': [
            {'x': 2, 'y': 1, 'type': 'plastic'},
            {'x': 5, 'y': 1, 'type': 'organic'},
            {'x': 9, 'y': 1, 'type': 'paper'},
            {'x': 13, 'y': 1, 'type': 'electronic'},
            {'x': 2, 'y': 10, 'type': 'paper'},
            {'x': 5, 'y': 10, 'type': 'plastic'},
            {'x': 9, 'y': 10, 'type': 'organic'},
            {'x': 13, 'y': 10, 'type': 'electronic'},
            {'x': 4, 'y': 4, 'type': 'plastic'},
            {'x': 11, 'y': 4, 'type': 'paper'},
            {'x': 7, 'y': 7, 'type': 'organic'},
        ],
    },
    {
        'id': 4,
        'name': 'High-Tech Eco Lab',
        'description': 'Tight lab maze with hazardous leaks.',
        'difficulty': 'Hard',
        'grid': [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,1],
            [1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,1],
            [1,0,1,0,0,0,1,0,0,0,1,0,0,0,1,1],
            [1,0,1,1,1,1,1,1,1,1,1,1,1,0,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,0,0,1,1,1,1,1,0,1],
            [1,0,0,0,0,0,1,0,0,1,0,0,0,0,0,1],
            [1,0,1,1,1,0,1,0,0,1,0,1,1,1,0,1],
            [1,0,1,0,0,0,0,0,0,0,0,0,0,1,0,1],
            [1,0,0,0,1,1,1,1,1,1,1,1,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        ],
        'chargingPad': {'x': 1, 'y': 9},
        'recyclingStation': {'x': 14, 'y': 1},
        'solarZones': [],
        'trash': [
            {'x': 2, 'y': 1, 'type': 'electronic'},
            {'x': 6, 'y': 1, 'type': 'hazardous'},
            {'x': 10, 'y': 1, 'type': 'electronic'},
            {'x': 13, 'y': 3, 'type': 'plastic'},
            {'x': 7, 'y': 5, 'type': 'hazardous'},
            {'x': 1, 'y': 5, 'type': 'organic'},
            {'x': 14, 'y': 5, 'type': 'paper'},
            {'x': 3, 'y': 7, 'type': 'organic'},
            {'x': 7, 'y': 9, 'type': 'hazardous'},
            {'x': 12, 'y': 7, 'type': 'paper'},
            {'x': 10, 'y': 9, 'type': 'hazardous'},
            {'x': 1, 'y': 1, 'type': 'plastic'},
            {'x': 14, 'y': 9, 'type': 'electronic'},
        ],
    },
]

QUIZ_QUESTIONS = [
    {
        'q': 'Which item CANNOT be recycled in a standard household recycling bin?',
        'options': [
            'Plastic beverage bottles',
            'Corrugated cardboard boxes',
            'Plastic shopping bags',
            'Aluminum soda cans',
        ],
        'correct': 2,
        'fact': 'Soft plastics clog sorting machinery and should be taken to specialized collection points.',
    },
    {
        'q': 'Recycling an aluminum can saves enough energy to run a TV for how long?',
        'options': ['10 minutes', '3 hours', '12 hours', '24 hours'],
        'correct': 1,
        'fact': 'Recycling aluminum saves roughly 95% of the energy required to make a new can.',
    },
    {
        'q': 'What is the best way to dispose of dead batteries?',
        'options': [
            'Throw them in general trash',
            'Put them in standard recycling',
            'Take them to a battery collection point',
            'Burn them in compost',
        ],
        'correct': 2,
        'fact': 'Batteries contain toxic metals and should be returned to a hazardous waste or battery recycling depot.',
    },
    {
        'q': 'What does closed-loop recycling mean?',
        'options': [
            'Recycling behind closed doors',
            'Making a product into the same product again',
            'Throwing recycling into a circular pit',
            'A constant truck loop of pickups',
        ],
        'correct': 1,
        'fact': 'Closed-loop recycling means materials are recycled back into the same product, preserving quality.',
    },
    {
        'q': 'Why is food waste in landfills bad for the environment?',
        'options': [
            'It smells good to pests',
            'It turns into stone',
            'It releases methane gas',
            'It has no impact',
        ],
        'correct': 2,
        'fact': 'Food waste in landfills decays without oxygen and releases methane, a powerful greenhouse gas.',
    },
]

TYPE_COLORS = {
    'plastic': YELLOW,
    'organic': GREEN,
    'paper': BLUE,
    'electronic': PINK,
    'hazardous': RED,
}

ICON_TEXT = {
    'plastic': 'P',
    'organic': 'O',
    'paper': 'D',
    'electronic': 'E',
    'hazardous': 'H',
}

@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    color: Tuple[int, int, int]
    size: float
    life: int
    max_life: int

    def update(self) -> None:
        self.x += self.vx
        self.y += self.vy
        self.life -= 1
        if self.life > 0 and self.color == GREEN:
            self.vx += math.sin(self.life * 0.1) * 0.05

    def draw(self, surface: pygame.Surface) -> None:
        alpha = max(0, min(255, int(255 * self.life / self.max_life)))
        color = (*self.color, alpha)
        radius = int(max(1, self.size * (self.life / self.max_life)))
        surf = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(surf, color, (radius, radius), radius)
        surface.blit(surf, (self.x - radius, self.y - radius))


class GameManager:
    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen
        pygame.display.set_caption('Eco-Vacuum Challenge')

        self.font = pygame.font.Font(None, 22)
        self.small_font = pygame.font.Font(None, 18)
        self.big_font = pygame.font.Font(None, 36)

        self.current_level_idx = 0
        self.score = 0
        self.points = 100
        self.game_state = 'playing'
        self.message = ''
        self.message_timer = 0

        self.robot_grid_pos: Point = (0, 0)
        self.robot_pixel_pos: Tuple[float, float] = (0.0, 0.0)
        self.robot_battery = 100.0
        self.robot_cargo: List[Dict[str, Any]] = []
        self.robot_heading = 0.0

        self.level: Dict[str, Any] = {}
        self.grid: List[List[int]] = []
        self.trash_list: List[Dict[str, Any]] = []
        self.particles: List[Particle] = []

        self.is_ai_mode = False
        self.ai_path: List[Point] = []
        self.ai_target: Optional[Dict[str, Any]] = None
        self.show_path = True
        self.show_frontier = True
        self.ai_decision_log: str = ''

        self.weights = {
            'wBattery': 4,
            'wClean': 5,
            'wSort': 5,
        }

        self.upgrades = {
            'battery': {'lvl': 1, 'max': 5, 'baseVal': 100, 'step': 25, 'baseCost': 40, 'costStep': 20},
            'motor': {'lvl': 1, 'max': 5, 'baseVal': 0.8, 'step': -0.12, 'baseCost': 50, 'costStep': 25},
            'cargo': {'lvl': 1, 'max': 5, 'baseVal': 5, 'step': 2, 'baseCost': 60, 'costStep': 30},
            'solar': {'lvl': 0, 'max': 3, 'baseVal': 0, 'step': 0.35, 'baseCost': 80, 'costStep': 45},
            'hazard': {'lvl': 0, 'max': 1, 'baseVal': 0, 'step': 1, 'baseCost': 100, 'costStep': 0},
        }

        self.input_cooldown = 150
        self.last_input_time = 0
        self.last_ai_move_time = 0

        self.current_quiz: Optional[Dict[str, Any]] = None
        self.quiz_active = False
        self.quiz_selected = -1
        self.quiz_result = ''

        self.load_level(self.current_level_idx)

    def get_max_battery(self) -> float:
        info = self.upgrades['battery']
        return info['baseVal'] + (info['lvl'] - 1) * info['step']

    def get_battery_drain_rate(self) -> float:
        info = self.upgrades['motor']
        mult = info['baseVal'] + (info['lvl'] - 1) * info['step']
        return 0.5 * mult

    def get_max_cargo(self) -> int:
        info = self.upgrades['cargo']
        return int(info['baseVal'] + (info['lvl'] - 1) * info['step'])

    def get_solar_rate(self) -> float:
        info = self.upgrades['solar']
        return info['lvl'] * info['step']

    def is_hazard_unlocked(self) -> bool:
        return self.upgrades['hazard']['lvl'] > 0

    def show_message(self, text: str, duration_ms: int = 2400) -> None:
        self.message = text
        self.message_timer = duration_ms

    def load_level(self, idx: int) -> None:
        self.current_level_idx = idx
        self.level = LEVELS[idx]
        self.grid = [row.copy() for row in self.level['grid']]
        self.trash_list = [item.copy() for item in self.level['trash']]
        self.robot_grid_pos = (self.level['chargingPad']['x'], self.level['chargingPad']['y'])
        self.robot_pixel_pos = (self.robot_grid_pos[0] * TILE_SIZE, self.robot_grid_pos[1] * TILE_SIZE)
        self.robot_heading = 0.0
        self.robot_battery = self.get_max_battery()
        self.robot_cargo = []
        self.ai_path = []
        self.ai_target = None
        self.game_state = 'playing'
        self.show_message(f'Loaded level: {self.level["name"]}', 2000)
        self.recalculate_ai()

    def can_move(self, x: int, y: int) -> bool:
        return 0 <= x < GRID_COLS and 0 <= y < GRID_ROWS and self.grid[y][x] == 0

    def move_robot_grid(self, dx: int, dy: int) -> bool:
        new_x = self.robot_grid_pos[0] + dx
        new_y = self.robot_grid_pos[1] + dy
        if self.can_move(new_x, new_y):
            self.robot_grid_pos = (new_x, new_y)
            self.robot_heading = math.atan2(dy, dx) if dx != 0 or dy != 0 else self.robot_heading
            self.robot_battery = max(0.0, self.robot_battery - self.get_battery_drain_rate())
            self.robot_pixel_pos = (new_x * TILE_SIZE, new_y * TILE_SIZE)
            audio_controller.play_pickup()
            self.spawn_particles(new_x, new_y, 2, GRAY)
            self.check_cell_events()
            self.recalculate_ai()
            return True
        audio_controller.play_error()
        return False

    def spawn_particles(self, x: int, y: int, count: int, color: Tuple[int, int, int]) -> None:
        for _ in range(count):
            px = x * TILE_SIZE + TILE_SIZE / 2
            py = y * TILE_SIZE + TILE_SIZE / 2
            angle = random.random() * math.pi * 2
            speed = random.uniform(0.8, 2.5)
            self.particles.append(Particle(px, py, math.cos(angle) * speed, math.sin(angle) * speed, color, random.uniform(2.5, 5.0), random.randint(18, 28), 28))

    def recalculate_ai(self) -> None:
        if not self.is_ai_mode or self.game_state != 'playing':
            return

        state = {
            'robotPos': self.robot_grid_pos,
            'battery': self.robot_battery,
            'maxBattery': self.get_max_battery(),
            'cargo': self.robot_cargo,
            'maxCargo': self.get_max_cargo(),
            'grid': self.grid,
            'trashList': self.trash_list,
            'chargingPad': self.level['chargingPad'],
            'recyclingStation': self.level['recyclingStation'],
            'unlockedHazardous': self.is_hazard_unlocked(),
        }

        decision = ai_controller.decide_next_action(state, self.weights)
        self.ai_target = decision
        target = decision['target']
        self.ai_path = ai_controller.find_path(self.grid, self.robot_grid_pos, target) or []
        self.ai_decision_log = f"Mode={decision['type']} Score={decision['score']:.1f} Target={target}"
        if self.ai_path and len(self.ai_path) > 1:
            self.ai_path = self.ai_path[1:]

    def check_cell_events(self) -> None:
        x, y = self.robot_grid_pos
        trash_index = next((i for i, t in enumerate(self.trash_list) if t['x'] == x and t['y'] == y), -1)
        if trash_index != -1:
            trash_item = self.trash_list[trash_index]
            if len(self.robot_cargo) < self.get_max_cargo():
                if trash_item['type'] == 'hazardous' and not self.is_hazard_unlocked():
                    self.show_message('Hazardous waste requires upgrade first!', 2200)
                    audio_controller.play_error()
                else:
                    self.robot_cargo.append(trash_item)
                    del self.trash_list[trash_index]
                    audio_controller.play_pickup()
                    self.spawn_particles(x, y, 12, TYPE_COLORS.get(trash_item['type'], WHITE))
                    self.show_message(f"Picked up {trash_item['type']}", 1400)
            else:
                self.show_message('Cargo hold full! Dump at the depot.', 1800)
                audio_controller.play_error()

        if self.robot_grid_pos == (self.level['recyclingStation']['x'], self.level['recyclingStation']['y']) and self.robot_cargo:
            total = 0
            for item in self.robot_cargo:
                if item['type'] == 'paper':
                    total += 8
                elif item['type'] == 'organic':
                    total += 10
                elif item['type'] == 'plastic':
                    total += 12
                elif item['type'] == 'electronic':
                    total += 16
                elif item['type'] == 'hazardous':
                    total += 25
            self.score += total
            self.points += total
            self.robot_cargo = []
            audio_controller.play_success()
            self.spawn_particles(x, y, 18, GREEN)
            self.show_message(f'Dumped cargo for {total} points', 2200)
            if random.random() < 0.35:
                self.trigger_quiz()

        if self.robot_battery <= 0 and self.game_state == 'playing':
            self.game_state = 'gameover'
            audio_controller.play_game_over()
            self.show_message('Battery depleted. Game Over.', 3200)

        if not self.trash_list and not self.robot_cargo and self.game_state == 'playing':
            self.game_state = 'complete'
            bonus = int(self.robot_battery * 0.5)
            self.points += bonus
            self.show_message(f'Level complete! Battery bonus +{bonus}', 3200)
            audio_controller.play_success()

    def trigger_quiz(self) -> None:
        self.quiz_active = True
        self.game_state = 'quiz'
        self.current_quiz = random.choice(QUIZ_QUESTIONS)
        self.quiz_selected = -1
        self.quiz_result = ''
        self.show_message('Quiz time! Answer to earn bonus points.', 2800)

    def update(self, dt: int) -> None:
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = ''

        if self.quiz_active:
            return

        if self.game_state != 'playing':
            return

        x, y = self.robot_grid_pos
        in_solar = any(zone['xStart'] <= x < zone['xEnd'] and zone['yStart'] <= y < zone['yEnd'] for zone in self.level['solarZones'])
        if in_solar and self.get_solar_rate() > 0:
            self.robot_battery = min(self.get_max_battery(), self.robot_battery + self.get_solar_rate() * dt / 1000.0)

        if self.robot_grid_pos == (self.level['chargingPad']['x'], self.level['chargingPad']['y']):
            self.robot_battery = min(self.get_max_battery(), self.robot_battery + 8 * dt / 1000.0)

        if self.is_ai_mode and self.ai_path and pygame.time.get_ticks() - self.last_ai_move_time > 180:
            next_step = self.ai_path.pop(0)
            dx = next_step[0] - self.robot_grid_pos[0]
            dy = next_step[1] - self.robot_grid_pos[1]
            self.move_robot_grid(dx, dy)
            self.last_ai_move_time = pygame.time.get_ticks()

        self.particles = [p for p in self.particles if p.life > 0]
        for p in self.particles:
            p.update()

        self.robot_pixel_pos = (
            self.robot_pixel_pos[0] + (self.robot_grid_pos[0] * TILE_SIZE - self.robot_pixel_pos[0]) * 0.22,
            self.robot_pixel_pos[1] + (self.robot_grid_pos[1] * TILE_SIZE - self.robot_pixel_pos[1]) * 0.22,
        )

    def draw_grid(self) -> None:
        for row in range(GRID_ROWS):
            for col in range(GRID_COLS):
                rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                if self.grid[row][col] == 1:
                    pygame.draw.rect(self.screen, GRAY, rect)
                else:
                    pygame.draw.rect(self.screen, DARK_GRAY, rect)
                pygame.draw.rect(self.screen, BLACK, rect, 1)

        for zone in self.level['solarZones']:
            rect = pygame.Rect(zone['xStart'] * TILE_SIZE, zone['yStart'] * TILE_SIZE, (zone['xEnd'] - zone['xStart']) * TILE_SIZE, (zone['yEnd'] - zone['yStart']) * TILE_SIZE)
            surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            surface.fill((*YELLOW, 60))
            self.screen.blit(surface, rect.topleft)
            pygame.draw.rect(self.screen, YELLOW, rect, 2)

        cp = self.level['chargingPad']
        cp_rect = pygame.Rect(cp['x'] * TILE_SIZE + 4, cp['y'] * TILE_SIZE + 4, TILE_SIZE - 8, TILE_SIZE - 8)
        pygame.draw.rect(self.screen, BLUE, cp_rect)
        self.draw_text('⚡', BLUE, cp_rect.center, size=24)

        rs = self.level['recyclingStation']
        rs_rect = pygame.Rect(rs['x'] * TILE_SIZE + 4, rs['y'] * TILE_SIZE + 4, TILE_SIZE - 8, TILE_SIZE - 8)
        pygame.draw.rect(self.screen, GREEN, rs_rect)
        self.draw_text('♻', GREEN, rs_rect.center, size=24)

        if self.is_ai_mode and self.show_frontier:
            for node in ai_controller.last_search_frontier:
                rect = pygame.Rect(node[0] * TILE_SIZE + 4, node[1] * TILE_SIZE + 4, TILE_SIZE - 8, TILE_SIZE - 8)
                surface = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
                surface.fill((*PINK, 40))
                self.screen.blit(surface, rect.topleft)

        if self.is_ai_mode and self.show_path and self.ai_path:
            points = [(self.robot_pixel_pos[0] + TILE_SIZE / 2, self.robot_pixel_pos[1] + TILE_SIZE / 2)]
            points += [(p[0] * TILE_SIZE + TILE_SIZE / 2, p[1] * TILE_SIZE + TILE_SIZE / 2) for p in self.ai_path]
            if len(points) > 1:
                pygame.draw.lines(self.screen, CYAN, False, points, 3)

        for trash in self.trash_list:
            cx = trash['x'] * TILE_SIZE + TILE_SIZE / 2
            cy = trash['y'] * TILE_SIZE + TILE_SIZE / 2
            color = TYPE_COLORS.get(trash['type'], WHITE)
            pygame.draw.circle(self.screen, color, (cx, cy), 10)
            self.draw_text(ICON_TEXT.get(trash['type'], '?'), BLACK, (cx, cy), size=16)

    def draw_robot(self) -> None:
        rx = int(self.robot_pixel_pos[0] + TILE_SIZE / 2)
        ry = int(self.robot_pixel_pos[1] + TILE_SIZE / 2)
        pygame.draw.circle(self.screen, WHITE, (rx, ry), 18)
        pygame.draw.circle(self.screen, BLUE, (rx, ry), 18, 3)
        dx = math.cos(self.robot_heading) * 16
        dy = math.sin(self.robot_heading) * 16
        pygame.draw.line(self.screen, BLACK, (rx, ry), (rx + dx, ry + dy), 3)

    def draw_ui(self) -> None:
        info_y = SCREEN_HEIGHT - 130
        pygame.draw.rect(self.screen, BLACK, (0, SCREEN_HEIGHT - 140, SCREEN_WIDTH, 140))

        self.draw_text(f'Level {self.current_level_idx + 1}: {self.level["name"]}', WHITE, (12, info_y + 12), align='topleft')
        self.draw_text(f'Score: {self.score}   Points: {self.points}   Mode: {"AI" if self.is_ai_mode else "Manual"}', WHITE, (12, info_y + 38), align='topleft')
        self.draw_text(f'Battery: {int(self.robot_battery)} / {int(self.get_max_battery())}', WHITE, (12, info_y + 62), align='topleft')
        self.draw_text(f'Cargo: {len(self.robot_cargo)} / {self.get_max_cargo()}', WHITE, (12, info_y + 86), align='topleft')
        self.draw_text(f'AI weights B:{self.weights["wBattery"]} C:{self.weights["wClean"]} S:{self.weights["wSort"]}', WHITE, (12, info_y + 110), align='topleft')

        if self.message:
            self.draw_text(self.message, YELLOW, (SCREEN_WIDTH // 2, info_y + 20), align='midtop')

        if self.game_state == 'gameover':
            self.draw_text('GAME OVER - Press R to restart', RED, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), align='center')
        elif self.game_state == 'complete':
            self.draw_text('LEVEL COMPLETE - Press N for next level', GREEN, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), align='center')

        if self.quiz_active and self.current_quiz:
            self.draw_text('QUIZ MODE', ORANGE, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 72), align='center')
            self.draw_multiline_text(self.current_quiz['q'], WHITE, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40), self.small_font)
            for idx, option in enumerate(self.current_quiz['options']):
                label = f'{idx + 1}. {option}'
                color = WHITE
                if self.quiz_selected == idx:
                    color = GREEN if self.quiz_result == 'correct' else RED
                self.draw_text(label, color, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + idx * 22), self.small_font)
            if self.quiz_result:
                self.draw_text(self.quiz_result, GREEN if self.quiz_result == 'correct' else RED, (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100), align='center')

        if self.ai_target:
            self.draw_text(f'AI target: {self.ai_target["type"]} {self.ai_target["target"]}', CYAN, (SCREEN_WIDTH - 12, info_y + 12), align='topright')
            self.draw_text(self.ai_decision_log, CYAN, (SCREEN_WIDTH - 12, info_y + 38), align='topright')

    def draw_text(self, text: str, color: Tuple[int, int, int], position: Tuple[int, int], size: Any = 20, align: str = 'topleft') -> None:
        if isinstance(size, pygame.font.Font):
            font = size
        else:
            size_int = int(size)
            font = self.font if size_int == 22 else self.big_font if size_int >= 30 else self.small_font if size_int <= 18 else self.font
        surf = font.render(text, True, color)
        rect = surf.get_rect()
        setattr(rect, align, position)
        self.screen.blit(surf, rect)

    def draw_multiline_text(self, text: str, color: Tuple[int, int, int], position: Tuple[int, int], font: pygame.font.Font) -> None:
        lines = text.split('\n')
        y_offset = 0
        for line in lines:
            surf = font.render(line, True, color)
            rect = surf.get_rect(center=(position[0], position[1] + y_offset))
            self.screen.blit(surf, rect)
            y_offset += surf.get_height() + 4

    def handle_keydown(self, event: pygame.event.EventType) -> None:
        now = pygame.time.get_ticks()
        if event.key == pygame.K_r:
            self.load_level(self.current_level_idx)
            return
        if event.key == pygame.K_n and self.game_state == 'complete':
            next_idx = (self.current_level_idx + 1) % len(LEVELS)
            self.load_level(next_idx)
            return
        if event.key == pygame.K_m:
            self.is_ai_mode = not self.is_ai_mode
            self.show_message('AI mode ' + ('enabled' if self.is_ai_mode else 'disabled'), 1800)
            if self.is_ai_mode:
                self.recalculate_ai()
            return
        if event.key == pygame.K_p:
            self.show_path = not self.show_path
            return
        if event.key == pygame.K_f:
            self.show_frontier = not self.show_frontier
            return
        if event.key in (pygame.K_7, pygame.K_8, pygame.K_9):
            if event.key == pygame.K_7:
                self.weights['wBattery'] = max(0, self.weights['wBattery'] - 1)
            elif event.key == pygame.K_8:
                self.weights['wClean'] = max(0, self.weights['wClean'] - 1)
            elif event.key == pygame.K_9:
                self.weights['wSort'] = max(0, self.weights['wSort'] - 1)
            self.recalculate_ai()
            return
        if event.key in (pygame.K_u, pygame.K_i, pygame.K_o, pygame.K_j, pygame.K_k):
            mapping = {
                pygame.K_u: 'battery',
                pygame.K_i: 'motor',
                pygame.K_o: 'cargo',
                pygame.K_j: 'solar',
                pygame.K_k: 'hazard',
            }
            self.buy_upgrade(mapping[event.key])
            return
        if event.key in (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5):
            if self.quiz_active and self.current_quiz is not None:
                selected = event.key - pygame.K_1
                self.quiz_selected = selected
                if selected == self.current_quiz['correct']:
                    self.quiz_result = 'correct'
                    self.points += 40
                    self.score += 40
                    audio_controller.play_success()
                else:
                    self.quiz_result = 'incorrect'
                    audio_controller.play_error()
                self.quiz_active = False
                self.game_state = 'playing'
                self.show_message('Quiz answered. Continue playing.', 2200)
            return

        if self.game_state != 'playing':
            return

        if now - self.last_input_time < self.input_cooldown:
            return

        movement = {
            pygame.K_w: (0, -1),
            pygame.K_UP: (0, -1),
            pygame.K_d: (1, 0),
            pygame.K_RIGHT: (1, 0),
            pygame.K_s: (0, 1),
            pygame.K_DOWN: (0, 1),
            pygame.K_a: (-1, 0),
            pygame.K_LEFT: (-1, 0),
        }
        if event.key in movement:
            dx, dy = movement[event.key]
            if self.move_robot_grid(dx, dy):
                self.last_input_time = now

    def buy_upgrade(self, key: str) -> None:
        info = self.upgrades[key]
        cost = info['baseCost'] + (info['lvl'] - (0 if key == 'hazard' else 1)) * info['costStep']
        if info['lvl'] >= info['max']:
            self.show_message('Upgrade already maxed', 1800)
            return
        if self.points < cost:
            self.show_message('Not enough points for upgrade', 1800)
            return
        self.points -= cost
        info['lvl'] += 1
        if key == 'battery':
            self.robot_battery += info['step']
        self.show_message(f'{key.capitalize()} upgraded!', 1800)
        audio_controller.play_upgrade()
        self.recalculate_ai()

    def draw(self) -> None:
        self.screen.fill(BLACK)
        self.draw_grid()
        self.draw_robot()
        self.draw_ui()
        for particle in self.particles:
            particle.draw(self.screen)
