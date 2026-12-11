import pygame as pg

from world_map import WorldMap
from projector import Projector
from player import Player
from entities import *
from abstract_entities import *
from game_state import state
from definitions import *
from entity_pool import *

def state_init():
    state.SCREEN_SIZE = (1536, 1024)
    state.TILE_SIZE = state.SCREEN_SIZE[0] / 8
    state.MAP_OPEN = True
    state.CENTER = (state.SCREEN_SIZE[0] / 2, state.SCREEN_SIZE[1] / 2)
    state.TILE_SIZE = 128

    state.window = pg.display.set_mode(state.SCREEN_SIZE)
    state.world_map = WorldMap()
    state.player = Player(state.CENTER[0] / state.TILE_SIZE,  state.CENTER[1] /  state.TILE_SIZE)
    state.projector = Projector(fov=90)
    state.entity_pool = EntityPool([
        Chest(4.5, 4.5, CHESTS["military"]),
        Pork(12, 12),
        Firearm(8, 8, 0, WEAPONS["m16"]),
        Grenade(6, 6, 0, M86),
    ])

    state.pressed_keys = []
    state.down_keys = []

    pg.font.init()
    
    state.font = pg.font.SysFont('Comic Sans MS', 30)
