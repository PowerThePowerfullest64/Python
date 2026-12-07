from world_map import WorldMap
from player import Player
import pygame as pg
import math

class Projector:
    def __init__(self, screen_width: int, player: Player, world_map: WorldMap, fov: int = 90):
        self.player = player
        self.world_map = world_map

        self.fov = math.radians(fov)

        self.ray_count = 200
        self.screen_width = screen_width
        self.slice_width = self.screen_width / self.ray_count
        self.angle_step = self.fov / self.ray_count
        self.step_length = 0.05
        self.max_steps = 400
        self.base_wall_height = 600
        self.view_height = 400
    
    def draw_frame(self, window: pg.Surface):
        self.raycast(window)

    def cast_ray(self, rayAngle):
        x = self.player.x
        y = self.player.y
        dx = math.cos(rayAngle)
        dy = math.sin(rayAngle)

        # Increment x and y until we hit a wall
        i = 0
        try:
            while self.world_map.WORLD[math.floor(y)][math.floor(x)] == 0:
                x += dx * self.step_length
                y += dy * self.step_length
                i += 1
                if i >= self.max_steps:
                    break # Prevent infinite loops
        except IndexError:
            pass

        distance = math.sqrt((x - self.player.x) ** 2 + (y - self.player.y) ** 2)
        distance = max(distance, 0.0001)
        wall_height = self.base_wall_height / distance

        return distance, wall_height

    def draw_wall_slice(self, window: pg.Surface, i, wall_height, slice_width):
        y_position = self.view_height - wall_height / 2
        pg.draw.rect(window, "blue", (i * slice_width, y_position, math.ceil(slice_width), wall_height))

    def raycast(self, window: pg.Surface):
        for i in range(self.ray_count):
            ray_angle = self.player.dir - self.fov / 2 + i * self.angle_step
            distance, wall_height = self.cast_ray(ray_angle)
            self.draw_wall_slice(window, i, wall_height, self.slice_width)