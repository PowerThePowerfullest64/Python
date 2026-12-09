import pygame as pg

from game_state import state

class Object:
    def __init__(self, x: float, y: float, name: str):
        self.x: float = x
        self.y: float = y
        self.name = name
        self.texture: pg.Surface

    def draw_on_map(self, offset: tuple[float, float]):
        self.map_texture: pg.Surface = pg.transform.scale(self.texture, (state.TILE_SIZE / 1.5, state.TILE_SIZE / 1.5))
        map_tex_width = state.TILE_SIZE / 1.5
        map_tex_height = state.TILE_SIZE / 1.5

        state.window.blit(self.map_texture, (self.x * state.TILE_SIZE - map_tex_width / 2 - offset[0], self.y * state.TILE_SIZE - map_tex_height / 2 - offset[1]))

    def interact(self):
        pass

class Chest(Object):
    def __init__(self, x, y, name):
        super().__init__(x, y, name)
        self.opened = False
        self.closed_tex: pg.Surface = pg.transform.scale(pg.image.load("sprites/chest_closed.png"), (512, 256))
        self.open_tex: pg.Surface = pg.transform.scale(pg.image.load("sprites/chest_opened.jpg"), (512, 256))

        self.texture: pg.Surface = self.closed_tex

    def interact(self):
        self.opened = not self.opened
        self.texture = self.open_tex if self.opened else self.closed_tex

    def draw_on_map(self, window: pg.Surface, offset: tuple[float, float]):
        self.map_texture: pg.Surface = pg.transform.scale(self.texture, (state.TILE_SIZE / 1.5, state.TILE_SIZE / 1.5))
        map_tex_width = state.TILE_SIZE / 1.5
        map_tex_height = state.TILE_SIZE / 1.5

        window.blit(self.map_texture, (self.x * state.TILE_SIZE - map_tex_width / 2 - offset[0], self.y * state.TILE_SIZE - map_tex_height / 2 - offset[1]))
        