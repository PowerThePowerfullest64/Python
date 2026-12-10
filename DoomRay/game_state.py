class GameState:
    def __init__(self):
        self.SCREEN_SIZE = (1024, 1024)
        self.TILE_SIZE = self.SCREEN_SIZE[0] / 8
        self.MAP_OPEN = True
        self.CENTER = (self.SCREEN_SIZE[0] / 2, self.SCREEN_SIZE[1] / 2)
        self.TILE_SIZE = 128

        self.window: any
        self.world_map: any
        self.player: any
        self.projector: any
        self.entity_list: list

        self.pressed_keys = []
        self.down_keys = []
        self.mouse_pressed = []
        self.mouse_down = []
                
        self.font: any

state = GameState()
"""hit the road, dude"""