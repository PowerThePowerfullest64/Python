"""Worlds best game type shit"""

import pygame as pg
import numpy as np
from world_map import WorldMap
from player import Player
from projector import Projector
import objects
import time

pg.init()

SCREEN_SIZE = (1024, 1024)
TILE_SIZE = SCREEN_SIZE[0] / 8
MAP_OPEN = True

window = pg.display.set_mode(SCREEN_SIZE)
world_map = WorldMap(TILE_SIZE)
player = Player()
projector = Projector(window.get_width(), player, world_map, fov=90)
object_list = [objects.Object(4.5, 4.5, "chest")]

dt = 0.0
last_time = time.time()

frame_count = 0
frame_timer = time.time()

running = True
while running:
    pg.event.pump()
    frame_count += 1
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
        player.draw(window, TILE_SIZE)
        [object.draw_on_map(window, TILE_SIZE) for object in object_list]
    else:
        projector.draw_frame(window, object_list)

    pg.display.flip()

    if frame_count % 1000 == 0:
        fps = frame_count / (time.time() - frame_timer)
        print(f"fps: {fps}")
        frame_timer = time.time()
        frame_count = 0