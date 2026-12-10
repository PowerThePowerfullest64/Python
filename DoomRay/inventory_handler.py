import pygame as pg
import math

from abstract_entities import Item
from game_state import state
from asset_manager import *

class Inventory:
    def __init__(self, slot_count: int = 2):
        self.slot_count = slot_count 
        self.inv_index: int = 0
        self.slots: list[Item] = [None] * self.slot_count
        
    def cycle(self):
        self.inv_index = (self.inv_index + 1) % self.slot_count
        print(f"Selected inv index {self.inv_index}!")

    def current_item(self) -> Item | None:
        return self.slots[self.inv_index]
    
    def draw_hud(self):
        if self.slots[self.inv_index] is None:
            return
    
        tex_path: pg.Surface = self.slots[self.inv_index].tex_path
        texture = AssetManager.get(tex_path, (512, 512))

        bottom_right_corner: tuple[int, int] = (state.window.width - texture.width, state.window.height - texture.height)

        state.window.blit(texture, bottom_right_corner)

    def pickup_item(self, item: Item):
        if self.current_item() is not None:
            return

        self.slots[self.inv_index] = item

    def drop_item(self):
        item = self.current_item()
        if item is None:
            return

        x = state.player.x + math.cos(state.player.dir) * state.player.drop_dist
        y = state.player.y + math.sin(state.player.dir) * state.player.drop_dist
        item.on_dropped(x, y)
        self.slots[self.inv_index] = None
