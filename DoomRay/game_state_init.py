from world_map import WorldMap
from projector import Projector
from player import Player
import objects
import pygame as pg

from game_state import state

def state_init():
    state.SCREEN_SIZE = (1024, 1024)
    state.TILE_SIZE = state.SCREEN_SIZE[0] / 8
    state.MAP_OPEN = True
    state.CENTER = (state.SCREEN_SIZE[0] / 2, state.SCREEN_SIZE[1] / 2)
    state.TILE_SIZE = 128

    state.window = pg.display.set_mode(state.SCREEN_SIZE)
    state.world_map = WorldMap()
    state.player = Player(state.CENTER[0] / state.TILE_SIZE,  state.CENTER[1] /  state.TILE_SIZE)
    state.projector = Projector(fov=70)
    state.object_list = [
        objects.Chest(4.5, 4.5, 0, "chest"),
        objects.Firearm(8, 8, 0, "M16", objects.FirearmDef(30, 800, objects.BulletDef(pg.transform.scale(pg.image.load("sprites/bullet.png"), (128, 128)), 45.0), pg.transform.scale(pg.image.load("sprites/m16.png"), (512, 512)))),
        objects.Pork(12, 12, 0.5, "Pork")
    ]

    state.pressed_keys = []
    state.down_keys = []

    pg.font.init()
    
    state.font = pg.font.SysFont('Comic Sans MS', 30)