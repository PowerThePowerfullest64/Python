import pygame as pg

# images = {
#     "chest": pg.image.load("sprites/chest.png")
# }
# sizes = {
#     "chest": (512, 256)
# }

class Object:
    def __init__(self, x: float, y: float, name: str, tile_size: int):
        self.x: float = x
        self.y: float = y
        self.name = name
        self.texture: pg.Surface

    def draw_on_map(self, window: pg.Surface, tile_size: int, offset: tuple[float, float]):
        self.map_texture: pg.Surface = pg.transform.scale(self.texture, (tile_size / 1.5, tile_size / 1.5))
        map_tex_width = tile_size / 1.5
        map_tex_height = tile_size / 1.5

        window.blit(self.map_texture, (self.x * tile_size - map_tex_width / 2 - offset[0], self.y * tile_size - map_tex_height / 2 - offset[1]))

    def interact(self):
        pass

class Chest(Object):
    def __init__(self, x, y, name, tile_size):
        super().__init__(x, y, name, tile_size)
        self.opened = False
        self.closed_tex: pg.Surface = pg.transform.scale(pg.image.load("sprites/chest_closed.png"), (512, 256))
        self.open_tex: pg.Surface = pg.transform.scale(pg.image.load("sprites/chest_opened.jpg"), (512, 256))

        self.texture: pg.Surface = self.closed_tex

    def interact(self):
        self.opened = not self.opened
        self.texture = self.open_tex if self.opened else self.closed_tex

    def draw_on_map(self, window: pg.Surface, tile_size: int, offset: tuple[float, float]):
        self.map_texture: pg.Surface = pg.transform.scale(self.texture, (tile_size / 1.5, tile_size / 1.5))
        map_tex_width = tile_size / 1.5
        map_tex_height = tile_size / 1.5

        window.blit(self.map_texture, (self.x * tile_size - map_tex_width / 2 - offset[0], self.y * tile_size - map_tex_height / 2 - offset[1]))
        