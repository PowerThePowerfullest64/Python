from world_map import WorldMap
from player import Player
import pygame as pg
import math
import objects
import numpy as np

class Projector:
    def __init__(self, screen_width: int, screen_height: int, player: Player, world_map: WorldMap, fov: int = 90):
        self.player = player
        self.world_map = world_map

        self.fov = math.radians(fov)

        self.ray_count = 100
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.slice_width = self.screen_width / self.ray_count
        self.angle_step = self.fov / self.ray_count
        self.step_length = 0.01
        self.max_steps = 500
        self.base_wall_height = 600

        self.floor_color = (0, 0, 155)
        self.wall_color= (20, 0, 255)
        self.darkness_factor: float = 0.1
        self.fisheye = False
    
    def draw_frame(self, window: pg.Surface, object_list: list[objects.Object]):
        self.draw_floor(window)
        self.raycast(window)
        self.draw_objects(window, object_list)

    def draw_floor(self, window: pg.Surface):
        pg.draw.rect(window, self.floor_color, (0, self.player.view_height, self.screen_width, max(0, self.screen_height - self.player.view_height)))
    
    def cast_ray(self, from_x: float, from_y: float, ray_angle: float):
        dx = math.cos(ray_angle)
        dy = math.sin(ray_angle)
        x, y = from_x, from_y

        # Increment x and y until we hit a wall
        i = 0
        try:
            while self.world_map.WORLD[math.floor(y)][math.floor(x)] == 0 and self.world_map.is_inside(math.floor(x), math.floor(y)):
                x += dx * self.step_length
                y += dy * self.step_length
                i += 1
                if i >= self.max_steps:
                    break # Prevent infinite loops
        except IndexError:
            pass

        distance = math.hypot(x - self.player.x, y - self.player.y)
        if not self.fisheye:
            distance *= math.cos(ray_angle - self.player.dir)
        distance = max(distance, 0.0001)

        wall_height = self.base_wall_height / distance
        return distance, wall_height

    def draw_wall_slice(self, window: pg.Surface, distance: int, i, wall_height, slice_width):
        y_position = self.player.view_height - wall_height / 2

        darkness: float = 1.0 + (distance * self.darkness_factor)
        color = [math.floor(self.wall_color[i] / darkness) for i in range(3)]

        pg.draw.rect(window, color, (i * slice_width, y_position, math.ceil(slice_width), wall_height))

    def raycast(self, window: pg.Surface):
        half_fov_tan = math.tan(self.fov / 2)
        for i in range(self.ray_count):
            camera_x = (2 * i / self.ray_count) - 1
            ray_angle = self.player.dir + math.atan(camera_x * half_fov_tan)

            distance, wall_height = self.cast_ray(self.player.x, self.player.y, ray_angle)
            self.draw_wall_slice(window, distance, i, wall_height, self.slice_width)

    def draw_objects(self, window: pg.Surface, object_list: list[objects.Object]):
        for object in object_list:
            dx = object.x - self.player.x
            dy = object.y - self.player.y
            angle = math.atan2(dy, dx)

            distance, wall_height = self.cast_ray(self.player.x, self.player.y, angle)
            dist_to_obj = math.hypot(dx, dy)
            wall_in_way = dist_to_obj > distance

            if wall_in_way:
                continue
            rel_angle = (angle - self.player.dir + math.pi) % (2 * math.pi) - math.pi
            if abs(rel_angle) > self.fov / 2:
                continue

            proj_wall_height = self.base_wall_height / dist_to_obj
            floor_y = self.player.view_height + (proj_wall_height / 2)

            y_position = floor_y + 10
            x_position = rel_angle / (self.fov / 2) * (self.screen_width / 2) + self.screen_width / 2
            size = 1.0 / dist_to_obj
            final_texture = pg.Surface(size=(size*object.texture.width, size*object.texture.height))
            final_texture = pg.transform.scale(object.texture, (size*object.texture.width, size*object.texture.height))
            
            window.blit(final_texture, (x_position - final_texture.width/2, y_position - final_texture.height/2))