"""The map of the world."""

import numpy as np
import pygame as pg
from objects import Object
from game_state import state

class WorldMap:
    def __init__(self):
        self.square = pg.Surface((state.TILE_SIZE, state.TILE_SIZE))
        self.square.fill("white")
        
        self.WORLD = np.ones((64, 64), dtype=np.uint8)
        # this should acctualy be (64, 64, world_leng, world_height) reminder huh why what is worldLength?

        self.WORLD[31][31] = 1

    def alive(x: int, y: int) -> np.uint8:
        pass

    def generate_world(steps: int = 10):
        pass

    def draw(self, window: pg.Surface, offset: tuple[float, float]):
        for y, row in enumerate(self.WORLD):
            for x, cell in enumerate(row):
                if cell == 1:
                    window.blit(self.square, (x * state.TILE_SIZE - offset[0], y * state.TILE_SIZE - offset[1]))

    def is_inside(self, x: int, y: int) -> bool:
        return x >= 0 and x < self.WORLD.shape[0] and y >= 0 and y < self.WORLD.shape[1]