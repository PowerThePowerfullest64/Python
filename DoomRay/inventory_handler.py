from objects import Object, Chest
import pygame as pg

from game_state import state

class Inventory:
    def __init__(self, slot_count: int = 2):
        self.slot_count = slot_count 
        self.inv_index: int = 0
        self.slots: list[Object] = [None] * self.slot_count
        self.slots[0] = Chest(0, 0, "chest")
        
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