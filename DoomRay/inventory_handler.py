from objects import Object, Chest
import pygame as pg

import math

from game_state import state
import time

class Inventory:
    def __init__(self, slot_count: int = 2):
        self.slot_count = slot_count 
        self.inv_index: int = 0
        self.slots: list[Object] = [None] * self.slot_count
        
    def cycle(self):
        self.inv_index = (self.inv_index + 1) % self.slot_count
        print(f"Selected inv index {self.inv_index}!")

    def current_item(self) -> Object | None:
        return self.slots[self.inv_index]
    
    def draw_hud(self):
        if self.slots[self.inv_index] is None:
            return
    
        object_texture: pg.Surface = self.slots[self.inv_index].texture
        final_texture = pg.transform.scale(object_texture, (512, 512))

        bottom_right_corner: tuple[int, int] = (state.window.width - final_texture.width, state.window.height - final_texture.height)

        state.window.blit(final_texture, bottom_right_corner)

    def pickup_item(self, obj: Object):
        if self.current_item() is not None:
            return

        obj.picked_up = True
        self.slots[self.inv_index] = obj

    def drop_item(self):
        item = self.current_item()
        if item is None:
            return

        item.x = state.player.x + math.cos(state.player.dir) * state.player.drop_dist
        item.y = state.player.y + math.sin(state.player.dir) * state.player.drop_dist
        item.picked_up = False
        self.slots[self.inv_index] = None