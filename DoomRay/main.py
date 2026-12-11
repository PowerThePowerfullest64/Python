"""Worlds best game type shit"""

import pygame as pg
import time

from game_state import state
from game_state_init import state_init

pg.init()

state_init()
pg.mouse.set_visible(False)
pg.event.set_grab(False)
minimap_size = 192

SKY_COLOR = (15, 0, 20)

dt = 0.0
last_time = time.time()
frame_count = 0
frame_timer = time.time()

# SPAWN GRENADES RAHH -----
from random import uniform
from entities import *
for _ in range(64):
    x = uniform(1.5, 14.5)
    y = uniform(1.5, 14.5)

    state.entity_pool.append(Grenade(x, y, 0, M86))
# DELETE ONCE DONE -----

running = True
pg.mouse.get_rel()
while running:
    pg.event.pump()
    
    if pg.mouse.get_focused():
        mx, my = pg.mouse.get_pos()
        mouse_move_x, mouse_move_y = mx - state.CENTER[0], my - state.CENTER[1]

        if mouse_move_x != 0 or mouse_move_y != 0:
            pg.mouse.set_pos(state.CENTER)
    else:
        mouse_move_x, mouse_move_y = 0, 0

    frame_count += 1
    state.pressed_keys = pg.key.get_just_pressed()
    state.down_keys = pg.key.get_pressed()
    state.mouse_pressed = pg.mouse.get_just_pressed()
    state.mouse_down = pg.mouse.get_pressed()

    if state.pressed_keys[pg.K_ESCAPE]:
        running = False
    if state.pressed_keys[pg.K_m]:
        state.MAP_OPEN = not state.MAP_OPEN

    for event in pg.event.get(pump=False):
        if event.type == pg.QUIT:
            running = False

    dt = time.time() - last_time
    last_time = time.time()
    state.player.update((mouse_move_x, mouse_move_y), dt)
    [obj.update(dt) for obj in state.entity_pool.entities]

    # sort entities by distance to prepare for drawing
    state.entity_pool.sort_by_distance()

    state.window.fill(SKY_COLOR)
    offset = (state.player.x * state.TILE_SIZE - state.CENTER[0],
              state.player.y * state.TILE_SIZE - state.CENTER[1])

    if state.MAP_OPEN:
        state.world_map.draw(state.window, offset)
        state.player.draw(state.window)
        [obj.draw_on_map(state.window, offset) for obj in state.entity_pool.entities]
    else:
        state.projector.draw_frame()

        minimap = pg.Surface((state.SCREEN_SIZE[0], state.SCREEN_SIZE[0]))
        state.world_map.draw(minimap, offset)
        state.player.draw(minimap)
        [object.draw_on_map(minimap, offset) for object in state.entity_pool.entities]

        minimap = pg.transform.scale(minimap, (minimap_size, minimap_size))

        state.window.blit(minimap, (10, 10))

        state.player.inventory.draw_hud()

    state.player.draw_ui()
    

    pg.display.flip()

    if time.time() - frame_timer >= 2:
        fps = frame_count / (time.time() - frame_timer)
        print(f"fps: {fps}")
        frame_timer = time.time()
        frame_count = 0
