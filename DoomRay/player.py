"""The player."""

import pygame as pg
import math
import numpy as np

from game_state import state
from inventory_handler import Inventory

class Player:
    def __init__(self, x: float = 0.0, y: float = 0.0):
        self.inventory = Inventory(2)
        
        self.x: float = x
        self.y: float = y
        self.dir = 0.0
        """Thats short for direction"""

        self.view_height = 400
        self.turn_speed = 0.003
        self.y_turn_speed = 350
        self.speed = 2.0
        self.run_factor = 2.0
        self.interaction_dist = 1.0
        self.drop_dist = 0.5
        self.fov = 90
        self.run_fov = 110

        self.dir_indicator_dist = 48.0
        self.radius = 32.0
        self.player_sprite = pg.Surface((self.radius*2, self.radius*2), flags=pg.SRCALPHA)
        pg.draw.circle(self.player_sprite, "yellow", (self.radius, self.radius), self.radius)

        self.health: float = 100.0
        self.max_health: float = self.health

        self.level: int = 0
        self.xp: float = 0.0
        self.xp_need_to_level_up = (self.level ** 2 + 5) * 2.5

    def update(self,mouse_movement: tuple[int, int], dt: float):
        GRID = state.world_map.WORLD
        """down_keys are ScancodeWrapper but..."""
        ax = 0.0
        ay = 0.0
        if state.pressed_keys[pg.K_e]:
            self.interact()
        if state.pressed_keys[pg.K_x]:
            self.inventory.cycle()
        if state.pressed_keys[pg.K_q]:
            self.inventory.drop_item()
        if state.mouse_pressed[0]:
            item = self.inventory.current_item()
            if item is not None:
                item.on_primary_pressed()
        if state.mouse_down[0]:
            item = self.inventory.current_item()
            if item is not None:
                item.on_primary_down()
            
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

        length = math.sqrt(ax*ax + ay*ay)
        if length != 0:
            ax /= length
            ay /= length
        
        self.dir += self.turn_speed * mouse_movement[0]
        self.view_height += self.turn_speed * mouse_movement[1] * -1 * self.y_turn_speed
        self.view_height = max(-512, min(1536, self.view_height))

        running = state.down_keys[pg.K_LSHIFT]
        real_speed = self.run_factor * self.speed if running else self.speed

        moved = length > 0
        target_fov = self.run_fov if running and moved else self.fov
        current_fov = math.degrees(state.projector.fov)
        if current_fov != target_fov:
            t = 1.0 - math.exp(-7.5 * dt)
            new_fov = current_fov + (target_fov - current_fov) * t
            state.projector.change_fov(new_fov)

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

        for entity in state.entity_list:
            if not entity.visible:
                continue
            
            dx, dy = entity.x - self.x, entity.y - self.y
            dist_sq = dx*dx + dy*dy

            if dist_sq < closest_dist:
                closest_dist = dist_sq
                closest_obj = entity

        if closest_obj is None:
            return
        if closest_dist > self.interaction_dist:
            return

        print(f"Interacting with '{closest_obj.name}'.")
        closest_obj.interact()
    
    def draw(self, window: pg.Surface):
        x, y = (state.CENTER[0] / state.TILE_SIZE, state.CENTER[1] / state.TILE_SIZE) if state.CENTER is not None else (self.x, self.y)
        window.blit(self.player_sprite, (x * state.TILE_SIZE - self.radius, y * state.TILE_SIZE - self.radius))
        pg.draw.circle(window, "red", (x * state.TILE_SIZE + math.cos(self.dir) * self.dir_indicator_dist, y * state.TILE_SIZE + math.sin(self.dir) * self.dir_indicator_dist), 4.0)

    def increase_xp(self, amount_of_xp_gained: float):
        self.xp += amount_of_xp_gained

        while self.xp_need_to_level_up <= self.xp:
            
            self.xp -= self.xp_need_to_level_up
            self.level += 1
            # print(f"Leveled up to level {self.level}. xp needed: {self.xp_need_to_level_up} and amount: {self.xp}")
            self.xp_need_to_level_up = (self.level ** 2 + 5) * 2.5

    def apply_damage(self, damage_amount: float):
        self.health -= damage_amount
        self.health = max(self.health, 0.0)

        if self.health <= 0:
            print("DEAD")

    def draw_bar(self, 
                 pos: tuple[int, int], length: float, height: float, 
                 color: pg.Color, 
                 current: float, maximum: float, 
                 window: pg.Surface):

        #draw outline
        width_of_outline = 5
        pg.draw.rect(window, (89, 89, 89), (pos[0], pos[1], length, height))
        #draw inside grey
        pg.draw.rect(window, (125, 125, 125), (pos[0] + width_of_outline, pos[1] + width_of_outline, length - width_of_outline * 2, height - width_of_outline * 2))
        #draw the filled bar
        length_of_filled_bar = (current / maximum) * (length - width_of_outline * 2)
        pg.draw.rect(window, color, (pos[0] + width_of_outline, pos[1] + width_of_outline, length_of_filled_bar, height - width_of_outline * 2))
                
        
    def draw_ui(self):
        bar_height = 50
        bar_seperation = 20

        #draw the health bar
        bar_length = math.sqrt(self.max_health + 100) * 10
        x_pos = state.SCREEN_SIZE[0] - bar_length
        y_pos = bar_seperation
        self.draw_bar((x_pos, y_pos), bar_length, bar_height, "red", self.health, self.max_health, state.window)

        #draw the xp bar
        bar_length = math.sqrt(self.xp_need_to_level_up + 100) * 10
        x_pos = state.SCREEN_SIZE[0] - bar_length
        y_pos = y_pos + bar_height + bar_seperation
        self.draw_bar((x_pos, y_pos), bar_length, bar_height, "green", self.xp, self.xp_need_to_level_up, state.window)
        #draw level
        text = state.font.render(f"{self.level}", False, "green")
        # y_pos = y_pos + bar_height + bar_seperation
        state.window.blit(text, (x_pos - (((self.level + 10) // 10) * 18 + 5), y_pos))
    