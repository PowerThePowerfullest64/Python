import numpy as np

from abstract_entities import *
from game_state import state
from operator import attrgetter

class EntityPool:
    def __init__(self, entities: list[Entity] = None):
        self.entities: list[Entity] = entities if entities is not None else []

    def sort_by_distance(self):
        px = state.player.x
        py = state.player.y

        self.entities.sort(
            key=lambda e: (px - e.x)**2 + (py - e.y)**2,
            reverse=True
        )

    def append(self, entity: Entity):
        self.entities.append(entity)

    def remove(self, entity: Entity):
        if isinstance(entity, Item) and entity.picked_up:
            state.player.inventory.delete_item(entity)
        self.entities.remove(entity)

    def extend(self, new_entities: list[Entity]):
        self.entities.extend(new_entities)
