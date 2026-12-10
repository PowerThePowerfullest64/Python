import pygame as pg
import math

from game_state import state
from abstract_entities import *
from definitions import *
from asset_manager import *

class Chest(Entity):
    def __init__(self, x: float, y: float, chest_def: ChestDef):
        self.chest_def = chest_def
        self.opened = False
        
        super().__init__(x, y, height=0.0, name=chest_def.name, tex_path=chest_def.closed_tex_path)

    def update_texture(self):
        if self.opened:
            self.tex_path = self.chest_def.open_tex_path
        else:
            self.tex_path = self.chest_def.closed_tex_path

    def interact(self):
        if self.chest_def.can_reclose:
            self.opened = not self.opened
        else:
            self.opened = True
        self.update_texture()

class Bullet(Entity):
    def __init__(self, x: float, y: float, height: float, angle: float, bullet_def: BulletDef):
        super().__init__(x, y, height, bullet_def.name, bullet_def.tex_path, bullet_def.size)

        self.bullet_def = bullet_def
        self.dir: tuple[float, float] = (math.cos(angle), math.sin(angle))

    def update(self, dt: float):
        self.x += self.dir[0] * self.bullet_def.speed * dt
        self.y += self.dir[1] * self.bullet_def.speed * dt

class Firearm(Item):
    def __init__(self, x, y, height, firearm_def: FirearmDef):
        super().__init__(x, y, height, firearm_def.name, firearm_def.size, firearm_def.held_size, firearm_def.dropped_tex_path, firearm_def.held_tex_path)
        self.firearm_def = firearm_def
        self.ammo_count = firearm_def.mag_size
        self.cooldown = 0.0

    def fire(self) -> bool:
        if self.ammo_count <= 0 or self.cooldown > 0.0:
            return False

        print("Shot with a firearm!")
        self.ammo_count -= 1
        self.cooldown = self.firearm_def.fire_cooldown
        bullet = Bullet(state.player.x, state.player.y, self.firearm_def.shoot_height, state.player.dir, self.firearm_def.bullet_def)
        state.entity_pool.append(bullet)

    def update(self, dt: float):
        if self.cooldown > 0.0:
            self.cooldown -= dt
            self.cooldown = max(self.cooldown, 0.0)

    def on_primary_pressed(self):
        if self.firearm_def.firemode != Firemode.SINGLE:
            return
        self.fire()

    def on_primary_down(self):
        if self.firearm_def.firemode != Firemode.AUTO:
            return
        self.fire()

class Pork(Entity):
    def __init__(self, x, y):
        super().__init__(x, y, height=0, name="John Pork", tex_path="sprites/pork.png")
        self.speed = 1.5

    def interact(self):
        print("You pet the cute little black pork on its head.")
    
    def update(self, dt: float):
        dx = state.player.x - self.x
        dy = state.player.y - self.y
        dist: float = math.sqrt(dx*dx + dy*dy)

        if dist < 1:
            return

        dir = (dx/dist, dy/dist)
        self.x += dir[0] * self.speed * dt
        self.y += dir[1] * self.speed * dt
