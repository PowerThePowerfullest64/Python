"""The player."""

import pygame as pg
import math

class Player:
    def __init__(self, x: float = 0.0, y: float = 0.0):
        self.x: float = x
        self.y: float = y
        self.dir = 0.0
        """Thats short for directin"""

        self.turn_speed = 2.0
        self.speed = 4.0
        self.run_factor = 2.0

        self.dir_indicator_dist = 48.0
        self.radius = 32.0
        self.player_sprite = pg.Surface((self.radius*2, self.radius*2), flags=pg.SRCALPHA)
        pg.draw.circle(self.player_sprite, "yellow", (self.radius, self.radius), self.radius)
        # self.player_sprite = pg.image.load("image.jpg")


    def update(self, down_keys, dt: float):
        """down_keys are ScancodeWrapper but..."""
        ax = 0.0
        ay = 0.0
    
        if down_keys[pg.K_w]:
            ax += math.cos(self.dir)
            ay += math.sin(self.dir)
        if down_keys[pg.K_s]:
            ax += -math.cos(self.dir)
            ay += -math.sin(self.dir)

        if down_keys[pg.K_d]:
            self.dir += math.pi / 2
            ax += math.cos(self.dir)
            ay += math.sin(self.dir)
            self.dir -= math.pi / 2
        if down_keys[pg.K_a]:
            self.dir -= math.pi / 2
            ax += math.cos(self.dir)
            ay += math.sin(self.dir)
            self.dir += math.pi / 2

        if down_keys[pg.K_e]:
            self.dir += self.turn_speed * dt
        if down_keys[pg.K_q]:
            self.dir -= self.turn_speed * dt

        real_speed = self.run_factor * self.speed if down_keys[pg.K_LSHIFT] else self.speed

        self.x += ax * real_speed * dt
        self.y += ay * real_speed * dt

        
    def draw(self, window: pg.Surface, tile_size: int):
        window.blit(self.player_sprite, (self.x * tile_size - self.radius, self.y * tile_size - self.radius))
        pg.draw.circle(window, "red", (self.x * tile_size + math.cos(self.dir) * self.dir_indicator_dist, self.y * tile_size + math.sin(self.dir) * self.dir_indicator_dist), 4.0)
        