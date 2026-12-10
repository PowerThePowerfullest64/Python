"""A new and improved way to use items and entities."""
import pygame as pg

from game_state import state
from asset_manager import *

class Entity:
    def __init__(self, x: float, y: float, height: float, name: str, tex_path: str, size: tuple[int, int] = (512, 512)):
        self.x = x
        self.y = y
        self.height = height
        self.name = name
        self.tex_path = tex_path
        self.size = size
        self.visible = True

    def update(self, dt: float) -> None:
        pass

    def interact(self) -> None:
        pass

    def draw_on_map(self, window: pg.Surface, offset: tuple[float, float]) -> None:
        """Draws an entity on the map."""
        if not self.visible:
            return
        icon_size = int(state.TILE_SIZE / 1.5)
        icon = AssetManager.get(self.tex_path, (icon_size, icon_size))
        px = self.x * state.TILE_SIZE - icon_size / 2 - offset[0]
        py = self.y * state.TILE_SIZE - icon_size / 2 - offset[1]
        window.blit(icon, (px, py))

class Item(Entity):
    def __init__(self, x: float, y: float, height: float, name: str, size: tuple[int, int],
                 held_size: tuple[int, int], dropped_tex_path: pg.Surface, held_tex_path: pg.Surface | None = None):
        super().__init__(x, y, height, name, dropped_tex_path, size)
        self.held_size = held_size
        self.dropped_tex_path = dropped_tex_path
        self.held_tex_path = held_tex_path or dropped_tex_path
        self.tex_path = dropped_tex_path
        self.picked_up = False

    def interact(self) -> None:
        self.on_picked_up()

    def update(self, dt):
        if self.picked_up:
            self.x = state.player.x
            self.y = state.player.y

    def on_picked_up(self) -> None:
        self.picked_up = True
        self.visible = False
        self.tex_path = self.held_tex_path
        state.player.inventory.pickup_item(self)

    def on_dropped(self, x: float, y: float) -> None:
        self.x, self.y = x, y
        self.picked_up = False
        self.visible = True
        self.tex_path = self.dropped_tex_path

    def on_primary_pressed(self) -> None:
        pass

    def on_primary_down(self) -> None:
        pass