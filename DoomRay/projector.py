import pygame as pg
import math
import numpy as np

from asset_manager import *
from game_state import state

class Projector:
    def __init__(self, fov: int = 70):

        self.ray_count = 120
        self.slice_width = state.SCREEN_SIZE[0] / self.ray_count
        self.step_length = 0.08
        self.max_steps = 150
        self.base_wall_height = 1000
        self.max_size = 5.0

        self.floor_color = (0, 0, 155)
        self.wall_color= (20, 0, 255)
        self.darkness_factor: float = 0.2
        self.fisheye = False

        self.change_fov(fov)

    def change_fov(self, target_deg):
        self.fov = math.radians(target_deg)
        self.angle_step = self.fov / self.ray_count
        self.half_fov_tan = math.tan(self.fov / 2)
        self.focal_scale = 1.0 / self.half_fov_tan
    
    def draw_frame(self):
        self.draw_floor()
        self.raycast()
        self.draw_entities()

    def draw_floor(self):
        pg.draw.rect(state.window, self.floor_color, (0, state.player.view_height, state.SCREEN_SIZE[0], max(0, state.SCREEN_SIZE[1] - state.player.view_height)))
    
    def cast_ray(self, from_x: float, from_y: float, ray_angle: float):
        dx = math.cos(ray_angle)
        dy = math.sin(ray_angle)

        map_x = math.floor(from_x)
        map_y = math.floor(from_y)

        delta_dist_x = abs(1.0 / dx) if dx != 0 else math.inf
        delta_dist_y = abs(1.0 / dy) if dy != 0 else math.inf

        if dx < 0:
            step_x = -1
            side_dist_x = (from_x - map_x) * delta_dist_x
        else:
            step_x = 1
            side_dist_x = (map_x + 1.0 - from_x) * delta_dist_x

        if dy < 0:
            step_y = -1
            side_dist_y = (from_y - map_y) * delta_dist_y
        else:
            step_y = 1
            side_dist_y = (map_y + 1.0 - from_y) * delta_dist_y

        hit = False
        side = 0
        steps = 0

        while not hit and steps < self.max_steps:
            if side_dist_x < side_dist_y:
                side_dist_x += delta_dist_x
                map_x += step_x
                side = 0
            else:
                side_dist_y += delta_dist_y
                map_y += step_y
                side = 1

            steps += 1

            # manual bounds check for increased performance?
            if map_x < 0 or map_y < 0 or map_x >= state.world_map.WORLD.shape[0] or map_y >= state.world_map.WORLD.shape[1]:
                break
            if state.world_map.WORLD[map_y][map_x] != 0:
                hit = True

        if side == 0:
            raw_dist = side_dist_x - delta_dist_x
        else:
            raw_dist = side_dist_y - delta_dist_y

        distance = raw_dist
        if not self.fisheye:
            distance *= math.cos(ray_angle - state.player.dir)
        distance = max(distance, 0.0001)

        wall_height = (self.base_wall_height / distance) * self.focal_scale
        return distance, wall_height, side

    def draw_wall_slice(self, distance: int, i, wall_height, slice_width, side: int):
        y_position = state.player.view_height - wall_height / 2

        darkness: float = 1.0 + (distance * self.darkness_factor)
        side_shade = 0.85 if side == 1 else 1.0
        color = [math.floor((self.wall_color[c] * side_shade) / darkness) for c in range(3)]

        pg.draw.rect(state.window, color, (i * slice_width, y_position, math.ceil(slice_width), wall_height))

    def raycast(self):
        half_fov_tan = math.tan(self.fov / 2)
        for i in range(self.ray_count):
            camera_x = (2 * i / self.ray_count) - 1
            ray_angle = state.player.dir + math.atan(camera_x * half_fov_tan)

            distance, wall_height, side = self.cast_ray(state.player.x, state.player.y, ray_angle)
            self.draw_wall_slice(distance, i, wall_height, self.slice_width, side)

    def draw_entities(self):
        for entity in state.entity_pool.entities:
            if not entity.visible:
                continue

            dx = entity.x - state.player.x
            dy = entity.y - state.player.y
            angle = math.atan2(dy, dx)

            rel_angle = (angle - state.player.dir + math.pi) % (2 * math.pi) - math.pi
            if abs(rel_angle) > self.fov / 2:
                continue

            distance, _, _ = self.cast_ray(state.player.x, state.player.y, angle)

            dist_to_obj = math.hypot(dx, dy)
            if dist_to_obj == 0.0:
                continue
            
            perp_dist = dist_to_obj * math.cos(rel_angle) if not self.fisheye else dist_to_obj
            if perp_dist > distance:
                continue

            camera_x = math.tan(rel_angle) / self.half_fov_tan
            x_position = (camera_x + 1) * (state.SCREEN_SIZE[0] / 2)

            proj_wall_height = (self.base_wall_height / perp_dist) * self.focal_scale
            floor_y = state.player.view_height + (proj_wall_height / 2) - entity.height * proj_wall_height
            y_position = floor_y + 10

            size = min((1.0 / perp_dist) * self.focal_scale, self.max_size)
            texture = AssetManager.get(entity.tex_path, (entity.size[0]*size, entity.size[1]*size))

            #print(f"Drawing {obj.name}: dist={dist_to_obj:.2f}, pos=({x_position:.0f}, {y_position:.0f})")
            state.window.blit(texture, (x_position - texture.width/2, y_position - texture.height/2))
