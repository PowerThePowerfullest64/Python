"""The map of the world."""

import numpy as np
import pygame as pg

class WorldMap:
    def __init__(self, TILE_SIZE: int):
        self.TILE_SIZE = TILE_SIZE

        self.square = pg.Surface((self.TILE_SIZE, self.TILE_SIZE))
        self.square.fill("white")
        
        self.WORLD = np.zeros((8, 8), dtype=np.uint8)
        self.WORLD[:] = [
            [0, 0, 0, 1, 1, 0, 1, 1,],
            [0, 1, 0, 0, 0, 0, 1, 1,],
            [1, 1, 0, 1, 0, 0, 1, 0,],
            [0, 0, 0, 0, 0, 0, 0, 0,],
            [0, 1, 0, 1, 0, 0, 1, 0,],
            [1, 0, 0, 1, 0, 0, 0, 1,],
            [0, 0, 0, 1, 1, 1, 0, 1,],
            [0, 1, 1, 1, 1, 0, 0, 1,],
        ]

    def draw(self, window: pg.Surface):
        for y, row in enumerate(self.WORLD):
            for x, cell in enumerate(row):
                if cell == 1:
                    window.blit(self.square, (x * self.TILE_SIZE, y * self.TILE_SIZE))