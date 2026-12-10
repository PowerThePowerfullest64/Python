"""The map of the world."""

import numpy as np
import pygame as pg
import random

from game_state import state

class WorldMap:
    def __init__(self):
        self.SEED = 2
        random.seed(self.SEED)

        self.square = pg.Surface((state.TILE_SIZE, state.TILE_SIZE))
        self.square.fill("white")
        self.floor_color = (100, 100, 100)
        
        self.WORLD = np.ones((16, 16), dtype=np.uint8)
        # this should acctualy be (64, 64, world_length, world_height) reminder huh why what is worldLength?

        # self.WORLD[31][31] = 1
        self.WORLD = self.generate_chunk(self.WORLD)

    def generate_chunk(self, chunk: np.ndarray):
        height, width = chunk.shape
        chunk.fill(1)  # Fill chunk with wall

        start = (1, 1)
        chunk[start] = 0
        stack = [start]

        # Step by 2 cells so walls remain between coridors type shift
        jump_len = 1
        directions = [(jump_len, 0), (-jump_len, 0), (0, jump_len), (0, -jump_len)]

        while stack:
            y, x = stack[-1]
            neighbors = []

            for dy, dx in directions:
                ny, nx = y + dy, x + dx
                if 1 <= ny < height - 1 and 1 <= nx < width - 1 and chunk[ny, nx] == 1:
                    neighbors.append((ny, nx, dy // 2, dx // 2))

            if neighbors:
                ny, nx, wall_dy, wall_dx = random.choice(neighbors)
                chunk[y + wall_dy, x + wall_dx] = 0  
                chunk[ny, nx] = 0                    
                stack.append((ny, nx))
            else:
                stack.pop() 

        return chunk

    def draw(self, window: pg.Surface, offset: tuple[float, float]):
        window.fill(self.floor_color)
        for y, row in enumerate(self.WORLD):
            for x, cell in enumerate(row):
                if cell == 1:
                    window.blit(self.square, (x * state.TILE_SIZE - offset[0], y * state.TILE_SIZE - offset[1]))

    def is_inside(self, x: int, y: int) -> bool:
        return 0 <= y < self.WORLD.shape[0] and 0 <= x < self.WORLD.shape[1]

if __name__ == "__main__":
    world_map = WorldMap()
    print(world_map.WORLD)