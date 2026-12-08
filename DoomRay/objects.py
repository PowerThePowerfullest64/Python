import pygame as pg

images = {
    "chest": pg.image.load("sprites/chest.png")
}
sizes = {
    "chest": (256, 164)
}
class Object:
    def __init__(self, x: float, y: float, name: str):
        self.x: float = x
        self.y: float = y
        self.texture: pg.Surface = images[name]

        try:
            self.width = sizes[name][0]
            self.height = sizes[name][1]
        except:
            self.width = self.texture.get_width()
            self.height = self.texture.get_height()

    def draw_on_map(self, window: pg.Surface, tile_size: int):
        window.blit(self.texture, (self.x * tile_size - self.width, self.y * tile_size - self.height))
