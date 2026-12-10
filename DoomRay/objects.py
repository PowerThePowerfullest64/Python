import pygame as pg

from game_state import state
import time

class Object:
    def __init__(self, x: float, y: float, name: str):
        self.x: float = x
        self.y: float = y
        self.name = name
        self.texture: pg.Surface
        self.picked_up: bool = False

    def draw_on_map(self, window: pg.Surface, offset: tuple[float, float]):
        if self.picked_up:
            return

        self.map_texture: pg.Surface = pg.transform.scale(self.texture, (state.TILE_SIZE / 1.5, state.TILE_SIZE / 1.5))
        map_tex_width = state.TILE_SIZE / 1.5
        map_tex_height = state.TILE_SIZE / 1.5

        window.blit(self.map_texture, (self.x * state.TILE_SIZE - map_tex_width / 2 - offset[0], self.y * state.TILE_SIZE - map_tex_height / 2 - offset[1]))

    def interact(self):
        state.player.inventory.pickup_item(self)
        state.player.increase_xp(2.0)

    def mouse_down_interaction(self):
            pass
    def mouse_pressed_interaction(self):
        pass

class Chest(Object):
    def __init__(self, x, y, name):
        super().__init__(x, y, name)
        self.opened = False
        self.closed_tex: pg.Surface = pg.transform.scale(pg.image.load("sprites/chest_closed.png"), (768, 768))
        self.open_tex: pg.Surface = pg.transform.scale(pg.image.load("sprites/chest_opened.png"), (768, 768))

        self.texture: pg.Surface = self.closed_tex

    def interact(self):
        self.opened = True
        self.texture = self.open_tex if self.opened else self.closed_tex

    def update(self, dt: float):
        pass

    def draw_on_map(self, window: pg.Surface, offset: tuple[float, float]):
        if self.picked_up:
            return

        self.map_texture: pg.Surface = pg.transform.scale(self.texture, (state.TILE_SIZE / 1.5, state.TILE_SIZE / 1.5))
        map_tex_width = state.TILE_SIZE / 1.5
        map_tex_height = state.TILE_SIZE / 1.5

        window.blit(self.map_texture, (self.x * state.TILE_SIZE - map_tex_width / 2 - offset[0], self.y * state.TILE_SIZE - map_tex_height / 2 - offset[1]))

class FirearmDef:
    def __init__(self, mag_size: int, rpm: int):
        self.mag_size = mag_size
        self.rpm = rpm

    def fire_cooldown(self) -> float:
        return 60.0 / self.rpm

class Firearm(Object):
    def __init__(self, x, y, name, firearm_def: FirearmDef):
        super().__init__(x, y, name)
        self.firarm_def: FirearmDef = firearm_def
        self.ammo_count: int = self.firarm_def.mag_size
        self.cooldown: float = 0.0
        self.texture = pg.transform.scale(pg.image.load("sprites/m16.png"), (512, 512))

    def fire(self) -> bool:
        if self.ammo_count <= 0 or self.cooldown > 0.0:
            return False

        print("Shot with a gun!")
        self.ammo_count -= 1
        self.cooldown = self.firarm_def.fire_cooldown()

    def update(self, dt: float):
        self.cooldown = max(self.cooldown - dt, 0.0)

    def mouse_down_interaction(self):
        self.fire()
    def mouse_pressed_interaction(self):
        pass
