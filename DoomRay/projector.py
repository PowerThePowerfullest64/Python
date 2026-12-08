from world_map import WorldMap
from player import Player
import pygame as pg
import math
import objects
import numpy as np

class Projector:
    def __init__(self, screen_width: int, player: Player, world_map: WorldMap, fov: int = 90):
        self.player = player
        self.world_map = world_map

        self.fov = math.radians(fov)

        self.ray_count = 200
        self.screen_width = screen_width
        self.slice_width = self.screen_width / self.ray_count
        self.angle_step = self.fov / self.ray_count
        self.step_length = 0.01
        self.max_steps = 1000
        self.base_wall_height = 600
        self.view_height = 400
    
    def draw_frame(self, window: pg.Surface, object_list: list[objects.Object]):
        self.raycast(window)
        self.draw_objects(window, object_list)

    def cast_ray(self, from_x: float, from_y: float, ray_angle: float):
        dx = math.cos(ray_angle)
        dy = math.sin(ray_angle)
        x, y = from_x, from_y

        # Increment x and y until we hit a wall
        i = 0
        hit_wall = True
        try:
            while self.world_map.WORLD[math.floor(y)][math.floor(x)] == 0:
                x += dx * self.step_length
                y += dy * self.step_length
                i += 1
                if i >= self.max_steps:
                    hit_wall = False
                    break # Prevent infinite loops
        except IndexError:
            hit_wall = False

        distance = math.sqrt((x - self.player.x) ** 2 + (y - self.player.y) ** 2)
        distance = max(distance, 0.0001)
        wall_height = self.base_wall_height / distance

        return distance, wall_height, hit_wall

    def draw_wall_slice(self, window: pg.Surface, i, wall_height, slice_width):
        y_position = self.view_height - wall_height / 2
        pg.draw.rect(window, "blue", (i * slice_width, y_position, math.ceil(slice_width), wall_height))

    def raycast(self, window: pg.Surface):
        for i in range(self.ray_count):
            ray_angle = self.player.dir - self.fov / 2 + i * self.angle_step
            distance, wall_height, hit_wall = self.cast_ray(self.player.x, self.player.y, ray_angle)
            self.draw_wall_slice(window, i, wall_height, self.slice_width)

    def draw_objects(self, window: pg.Surface, object_list: list[objects.Object]):
        for object in object_list:
            dx = object.x - self.player.x
            dy = object.y - self.player.y
            angle = math.atan2(dy, dx)

            distance, wall_height, hitted = self.cast_ray(self.player.x, self.player.y, angle)
            wall_in_way = dx*dx + dy*dy > distance
            if wall_in_way:
                continue
            rel_angle = angle - self.player.dir
            if abs(rel_angle) > self.fov / 2:
                continue

            y_position = self.view_height - wall_height / 2
            x_position = rel_angle / (self.fov / 2) * (self.screen_width / 2) + self.screen_width / 2
            size = 1.0 / distance
            final_texture = pg.Surface(size=(size*object.width, size*object.height))
            final_texture = pg.transform.scale(object.texture.copy(), (size*object.width, size*object.height))
            
            window.blit(final_texture, (x_position - final_texture.get_width()/2, y_position - final_texture.get_height()/2))
            