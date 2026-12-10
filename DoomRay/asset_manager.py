import pygame as pg

class AssetManager:
    def __init__(self):
        raise Exception("Hell nah don't instance ts dawg")

    cache: dict[tuple[str, tuple[int, int] | None], pg.Surface] = {}

    @classmethod
    def get(cls, path: str, size: tuple[int, int] | None = None) -> pg.Surface:
        key = (path, size)
        if key not in cls.cache:
            surf = pg.image.load(path).convert_alpha()
            if size is not None:
                surf = pg.transform.scale(surf, size)
            cls.cache[key] = surf
        return cls.cache[key]
