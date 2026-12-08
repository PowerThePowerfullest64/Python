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
CENTER = (SCREEN_SIZE[0] / 2, SCREEN_SIZE[1] / 2)
pg.mouse.set_visible(False)
pg.event.set_grab(False)
minimap_size = 192

window = pg.display.set_mode(SCREEN_SIZE)
world_map = WorldMap(TILE_SIZE)
player = Player(CENTER[0] / TILE_SIZE, CENTER[1] / TILE_SIZE)
projector = Projector(window.get_width(), window.get_height(), player, world_map, fov=90)
object_list = [objects.Chest(4.5, 4.5, "chest", TILE_SIZE)]

dt = 0.0
last_time = time.time()
frame_count = 0
frame_timer = time.time()

running = True

pg.mouse.get_rel()
while running:
    pg.event.pump()
    
    if pg.mouse.get_focused():
        mx, my = pg.mouse.get_pos()
        mouse_move_x, mouse_move_y = mx - CENTER[0], my - CENTER[1]

        if mouse_move_x != 0 or mouse_move_y != 0:
            pg.mouse.set_pos(CENTER)
    else:
        mouse_move_x, mouse_move_y = 0, 0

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
    player.update(down_keys, (mouse_move_x, mouse_move_y), world_map.WORLD, object_list, dt)

    window.fill("black")
    offset = (player.x * TILE_SIZE - CENTER[0], 
              player.y * TILE_SIZE - CENTER[1])

    if MAP_OPEN:
        world_map.draw(window, offset)
        player.draw(window, TILE_SIZE, CENTER)
        [object.draw_on_map(window, TILE_SIZE, offset) for object in object_list]
    else:
        projector.draw_frame(window, object_list)

        minimap = pg.Surface(SCREEN_SIZE)
        world_map.draw(minimap, offset)
        player.draw(minimap, TILE_SIZE, CENTER)
        [object.draw_on_map(minimap, TILE_SIZE, offset) for object in object_list]

        minimap = pg.transform.scale(minimap, (minimap_size, minimap_size))

        window.blit(minimap, (10, 10))
        

    pg.display.flip()

    if time.time() - frame_timer >= 2:
        fps = frame_count / (time.time() - frame_timer)
        print(f"fps: {fps}")
        frame_timer = time.time()
        frame_count = 0