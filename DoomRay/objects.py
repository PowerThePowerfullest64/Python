import pygame as pg

from game_state import state
import time
import math

class Object:
    def __init__(self, x: float, y: float, height: float, name: str):
        self.x: float = x
        self.y: float = y
        self.height: float = height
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

    def on_picked_up(self):
        self.picked_up = True
        state.player.inventory.pickup_item(self)

    def on_dropped(self):
        self.picked_up = False

    def interact(self):
        self.on_picked_up()
        state.player.increase_xp(10.0)

    def mouse_down_interaction(self):
        pass
    def mouse_pressed_interaction(self):
        pass

class Chest(Object):
    def __init__(self, x, y, height, name):
        super().__init__(x, y, height, name)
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

class BulletDef:
    def __init__(self, texture: pg.Surface, speed: float):
        self.texture = texture
        self.speed = speed

class Bullet(Object):
    def __init__(self, x, y, height, name, bullet_def: BulletDef, angle_dir: float):
        super().__init__(x, y, height, name)
        self.bullet_def: BulletDef = bullet_def
        self.dir = (math.cos(angle_dir), math.sin(angle_dir))
        self.texture = bullet_def.texture

    def update(self, dt: float):
        self.x += self.dir[0] * self.bullet_def.speed * dt
        self.y += self.dir[1] * self.bullet_def.speed * dt

    def interact(self):
        pass

class FirearmDef:
    def __init__(self, mag_size: int, rpm: int, bullet_def: BulletDef, dropped_tex: pg.Surface, picked_up_tex: pg.Surface = None):
        self.mag_size = mag_size
        self.rpm = rpm
        self.bullet_def: BulletDef = bullet_def
        self.dropped_tex: pg.Surface = dropped_tex
        self.picked_up_tex: pg.Surface = picked_up_tex if picked_up_tex else dropped_tex

    def fire_cooldown(self) -> float:
        return 60.0 / self.rpm

class Firearm(Object):
    def __init__(self, x, y, height, name, firearm_def: FirearmDef):
        super().__init__(x, y, height, name)
        self.firearm_def: FirearmDef = firearm_def
        self.ammo_count: int = self.firearm_def.mag_size
        self.cooldown: float = 0.0
        self.texture = self.firearm_def.dropped_tex

    def fire(self) -> bool:
        if self.ammo_count <= 0 or self.cooldown > 0.0:
            return False

        print("Shot with a gun!")
        self.ammo_count -= 1
        self.cooldown = self.firearm_def.fire_cooldown()
        state.object_list.append(Bullet(state.player.x, state.player.y, 0.4, self.name, self.firearm_def.bullet_def, state.player.dir))

        
    def interact(self):
        super().interact()
    
    def on_picked_up(self):
        super().on_picked_up()
        self.texture = self.firearm_def.picked_up_tex

    def on_dropped(self):
        super().on_dropped()
        self.texture = self.firearm_def.dropped_tex

    def update(self, dt: float):
        self.cooldown = max(self.cooldown - dt, 0.0)

    def mouse_down_interaction(self):
        self.fire()
    def mouse_pressed_interaction(self):
        pass

class Pork(Object):
    def __init__(self, x, y, height, name):
        super().__init__(x, y, height, name)
        self.speed = 2.5
        self.texture = pg.transform.scale(pg.image.load("sprites/pork.png"), (512, 512))

    def update(self, dt: float):
        dx = state.player.x - self.x
        dy = state.player.y - self.y
        dist: float = math.sqrt(dx*dx + dy*dy)

        if dist < 1:
            return

        dir = (dx/dist, dy/dist)
        self.x += dir[0] * self.speed * dt
        self.y += dir[1] * self.speed * dt

    def interact(self):
        print("You pet the scary black pork <3") #son
