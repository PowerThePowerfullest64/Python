"""Worlds best game type shit"""

import pygame as pg
import numpy as np
import world_map
import player
import time

pg.init()

SCREEN_SIZE = (1024, 1024)
TILE_SIZE = 128
MAP_OPEN = True

window = pg.display.set_mode(SCREEN_SIZE)
world_map = world_map.WorldMap(TILE_SIZE)
player = player.Player()

dt = 0.0
last_time = time.time()

running = True
while running:
    pg.event.pump()
    pressed_keys = pg.key.get_just_pressed()
    down_keys = pg.key.get_pressed()

    if pressed_keys[pg.K_ESCAPE]:
        running = False
    if pressed_keys[pg.K_m]:
        MAP_OPEN = not MAP_OPEN

    for event in pg.event.get(pump=False):
        if event.type == pg.QUIT:
            running = False

    dt = time.time() - last_time
    last_time = time.time()
    player.update(down_keys, dt)

    window.fill("black")

    if MAP_OPEN:
        world_map.draw(window)
        player.draw(window)

    pg.display.flip()
