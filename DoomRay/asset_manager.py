import pygame as pg

class AssetManager:
    def __init__(self):
        raise Exception("Hell nah don't instance ts dawg")

    base_cache: dict[str, pg.Surface] = {}
    scaled_cache: dict[tuple[str, int, int], pg.Surface] = {}

    @classmethod
    def get(cls, path: str, size: tuple[float, float] | None = None) -> pg.Surface:
        # 1. Load from disk only ONCE per path
        base = cls.base_cache.get(path)
        if base is None:
            base = pg.image.load(path).convert_alpha()
            cls.base_cache[path] = base

        if size is None:
            return base

        w = max(2, (int(size[0]) + 1) & ~1)
        h = max(2, (int(size[1]) + 1) & ~1)

        key = (path, w, h)
        surf = cls.scaled_cache.get(key)
        if surf is None:
            surf = pg.transform.scale(base, (w, h))
            cls.scaled_cache[key] = surf
        return surf
