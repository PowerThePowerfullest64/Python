from world_map import WorldMap
from player import Player
import pygame as pg
import math
import objects
import numpy as np

from game_state import state

class Projector:
    def __init__(self, fov: int = 90):
        self.fov = math.radians(fov)

        self.ray_count = 120
        self.slice_width = state.SCREEN_SIZE[0] / self.ray_count
        self.angle_step = self.fov / self.ray_count
        self.step_length = 0.08
        self.max_steps = 150
        self.base_wall_height = 1000
        self.max_size = 5.0

        self.floor_color = (0, 0, 155)
        self.wall_color= (20, 0, 255)
        self.darkness_factor: float = 0.3
        self.fisheye = False
    
    def draw_frame(self):
        self.draw_floor()
        self.raycast()
        self.draw_objects()

    def draw_floor(self):
        pg.draw.rect(state.window, self.floor_color, (0, state.player.view_height, state.SCREEN_SIZE[0], max(0, state.SCREEN_SIZE[1] - state.player.view_height)))
    
    def cast_ray(self, from_x: float, from_y: float, ray_angle: float):
        dx = math.cos(ray_angle)
        dy = math.sin(ray_angle)
        x, y = from_x, from_y

        # Increment x and y until we hit a wall
        i = 0
        try:
            while state.world_map.WORLD[math.floor(y)][math.floor(x)] == 0 and state.world_map.is_inside(math.floor(x), math.floor(y)):
                x += dx * self.step_length
                y += dy * self.step_length
                i += 1
                if i >= self.max_steps:
                    break # Prevent infinite loops
        except IndexError:
            pass

        distance = math.hypot(x - state.player.x, y - state.player.y)
        if not self.fisheye:
            distance *= math.cos(ray_angle - state.player.dir)
        distance = max(distance, 0.0001)

        wall_height = self.base_wall_height / distance
        return distance, wall_height

    def draw_wall_slice(self, distance: int, i, wall_height, slice_width):
        y_position = state.player.view_height - wall_height / 2

        darkness: float = 1.0 + (distance * self.darkness_factor)
        color = [math.floor(self.wall_color[i] / darkness) for i in range(3)]

        pg.draw.rect(state.window, color, (i * slice_width, y_position, math.ceil(slice_width), wall_height))

    def raycast(self):
        half_fov_tan = math.tan(self.fov / 2)
        for i in range(self.ray_count):
            camera_x = (2 * i / self.ray_count) - 1
            ray_angle = state.player.dir + math.atan(camera_x * half_fov_tan)

            distance, wall_height = self.cast_ray(state.player.x, state.player.y, ray_angle)
            self.draw_wall_slice(distance, i, wall_height, self.slice_width)

    def draw_objects(self):
        for obj in state.object_list:
            if obj.picked_up:
                continue

            dx = obj.x - state.player.x
            dy = obj.y - state.player.y
            angle = math.atan2(dy, dx)

            rel_angle = (angle - state.player.dir + math.pi) % (2 * math.pi) - math.pi
            if abs(rel_angle) > self.fov / 2:
                continue

            distance, wall_height = self.cast_ray(state.player.x, state.player.y, angle)

            dist_to_obj = math.hypot(dx, dy)
            if dist_to_obj == 0.0:
                continue
            
            wall_in_way = dist_to_obj > distance

            if wall_in_way:
                continue

            proj_wall_height = self.base_wall_height / dist_to_obj
            floor_y = state.player.view_height + (proj_wall_height / 2) -  obj.height * state.TILE_SIZE

            y_position = floor_y + 10
            x_position = rel_angle / (self.fov / 2) * (state.SCREEN_SIZE[0] / 2) + state.SCREEN_SIZE[1] / 2
            size = min(1.0 / dist_to_obj, self.max_size)
            # final_texture = pg.Surface(size=(size*object.texture.width, size*object.texture.height))
            final_texture = pg.transform.scale(obj.texture, (size*obj.texture.width, size*obj.texture.height))

            #print(f"Drawing {obj.name}: dist={dist_to_obj:.2f}, pos=({x_position:.0f}, {y_position:.0f})")
            state.window.blit(final_texture, (x_position - final_texture.width/2, y_position - final_texture.height/2))