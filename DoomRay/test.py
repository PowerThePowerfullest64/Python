from dataclasses import dataclass
import math
import pygame as pg
from game_state import state

import pygame as pg

class AssetManager:
    cache: dict[tuple[str, tuple[int, int] | None], pg.Surface] = {}

    @classmethod
    def get(cls, path: str, size: tuple[int, int] | None = None) -> pg.Surface:
        key = (path, size)
        if key not in cls.cache:
            surf = pg.image.load(path).convert_alpha()
            if size is not None:
                surf = pg.transform.scale(surf, size)
            cls.cache[key] = surf
        return cls.cache[key]

class Entity:
    def __init__(self, x: float, y: float, height: float, name: str, texture: pg.Surface):
        self.x = x
        self.y = y
        self.height = height
        self.name = name
        self.texture = texture
        self.visible_on_map = True

    def update(self) -> None:
        pass

    def interact(self) -> None:
        pass

    def draw_on_map(self, window: pg.Surface, offset: tuple[float, float], tile_size: float) -> None:
        if not self.visible_on_map:
            return
        size = int(tile_size / 1.5)
        icon = pg.transform.scale(self.texture, (size, size))  # Better: cache this per texture!
        px = self.x * tile_size - size / 2 - offset[0]
        py = self.y * tile_size - size / 2 - offset[1]
        window.blit(icon, (px, py))


class Item(Entity):
    def __init__(self, x: float, y: float, height: float, name: str,
                 dropped_tex: pg.Surface, held_tex: pg.Surface | None = None):
        super().__init__(x, y, height, name, dropped_tex)
        self.dropped_tex = dropped_tex
        self.held_tex = held_tex or dropped_tex
        self.picked_up = False

    def interact(self) -> None:
        self.on_picked_up()
        state.player.increase_xp(10.0)

    def on_picked_up(self) -> None:
        self.picked_up = True
        self.visible_on_map = False
        self.texture = self.held_tex
        state.player.inventory.pickup_item(self)

    def on_dropped(self, x: float, y: float) -> None:
        self.x, self.y = x, y
        self.picked_up = False
        self.visible_on_map = True
        self.texture = self.dropped_tex

    def on_primary_down(self) -> None:
        pass

    def on_primary_hold(self) -> None:
        pass