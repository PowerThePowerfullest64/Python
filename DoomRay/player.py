"""The player."""

import pygame as pg
import math
import numpy as np
from game_state import state
from inventory_handler import Inventory
from objects import Object

class Player:
    def __init__(self, x: float = 0.0, y: float = 0.0):
        self.inventory = Inventory(2)
        
        self.x: float = x
        self.y: float = y
        self.dir = 0.0
        """Thats short for directin"""

        self.view_height = 400
        self.turn_speed = 0.003
        self.y_turn_speed = 350
        self.speed = 2.0
        self.run_factor = 2.0
        self.interaction_dist = 1.0

        self.dir_indicator_dist = 48.0
        self.radius = 32.0
        self.player_sprite = pg.Surface((self.radius*2, self.radius*2), flags=pg.SRCALPHA)
        pg.draw.circle(self.player_sprite, "yellow", (self.radius, self.radius), self.radius)

    def update(self,mouse_movement: tuple[int, int], dt: float):
        GRID = state.world_map.WORLD
        """down_keys are ScancodeWrapper but..."""
        ax = 0.0
        ay = 0.0
        if state.pressed_keys[pg.K_e]:
            self.interact(state.object_list)

        if state.pressed_keys[pg.K_x]:
            self.inventory.cycle()
            
        if state.down_keys[pg.K_w]:
            ax += math.cos(self.dir)
            ay += math.sin(self.dir)
        if state.down_keys[pg.K_s]:
            ax += -math.cos(self.dir)
            ay += -math.sin(self.dir)

        if state.down_keys[pg.K_d]:
            self.dir += math.pi / 2
            ax += math.cos(self.dir)
            ay += math.sin(self.dir)
            self.dir -= math.pi / 2
        if state.down_keys[pg.K_a]:
            self.dir -= math.pi / 2
            ax += math.cos(self.dir)
            ay += math.sin(self.dir)
            self.dir += math.pi / 2

        
        self.dir += self.turn_speed * mouse_movement[0]
        self.view_height += self.turn_speed * mouse_movement[1] * -1 * self.y_turn_speed
        self.view_height = max(-512, min(1536, self.view_height))

        real_speed = self.run_factor * self.speed if state.down_keys[pg.K_LSHIFT] else self.speed

        mx = ax * real_speed * dt
        my = ay * real_speed * dt

        self.x += mx
        if self.is_colliding(GRID):
            self.x -= mx

        self.y += my
        if self.is_colliding(GRID):
            self.y -= my

    def is_colliding(self, GRID: np.ndarray):
        grid_width = GRID.shape[0]
        grid_height = GRID.shape[1]

        x = math.floor(self.x)
        y = math.floor(self.y)

        if x < 0 or y < 0 or x >= grid_width or y >= grid_height:
            return True

        return GRID[y][x] == 1

    def interact(self):
        closest_dist = math.inf
        closest_obj = None

        for obj in state.object_list:
            dx, dy = obj.x - self.x, obj.y - self.y
            dist_sq = dx*dx + dy*dy

            if dist_sq < closest_dist:
                closest_dist = dist_sq
                closest_obj = obj

        if closest_obj is None:
            return
        if closest_dist > self.interaction_dist:
            return

        print(f"Interacting with '{obj.name}'.")
        obj.interact()
    
    def draw(self, window: pg.Surface):
        x, y = (state.CENTER[0] / state.TILE_SIZE, state.CENTER[1] / state.TILE_SIZE) if state.CENTER is not None else (self.x, self.y)
        window.blit(self.player_sprite, (x * state.TILE_SIZE - self.radius, y * state.TILE_SIZE - self.radius))
        pg.draw.circle(window, "red", (x * state.TILE_SIZE + math.cos(self.dir) * self.dir_indicator_dist, y * state.TILE_SIZE + math.sin(self.dir) * self.dir_indicator_dist), 4.0)