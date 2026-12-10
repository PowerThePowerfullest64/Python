from enum import Enum
from dataclasses import dataclass, field

@dataclass(frozen=True)
class BulletDef:
    name: str
    tex_path: str
    speed: float
    damage: float = 10
    size: tuple[int, int] = (128, 128)

class Firemode(Enum):
    SINGLE = 0
    AUTO = 1

@dataclass(frozen=True)
class FirearmDef:
    name: str
    dropped_tex_path: str
    size: tuple[int, int]
    held_size: tuple[int, int]

    rpm: int
    mag_size: int
    bullet_def: BulletDef
    shoot_height: float

    held_tex_path: str | None = None
    firemode: Firemode = Firemode.SINGLE
    fire_cooldown: float = field(init=False)

    def __post_init__(self):
        if self.rpm <= 0:
            raise ValueError("RPM must be greater than 0")
        object.__setattr__(self, "fire_cooldown", 60.0 / self.rpm)

AMMO_556 = BulletDef(name="5.56mm", tex_path="sprites/bullet.png", speed=50.0, damage=20.0)

WEAPONS: dict[str, FirearmDef] = {
    "m16": FirearmDef(
        name="M16",
        size=(512, 512),
        held_size=(900, 700),
        mag_size=30,
        rpm=800,
        bullet_def=AMMO_556,
        shoot_height=0.4,
        dropped_tex_path="sprites/m16.png",
        held_tex_path="sprites/doomlike.png",
        firemode=Firemode.AUTO,
    ),
}

@dataclass(frozen=True)
class ChestDef:
    name: str
    closed_tex_path: str
    open_tex_path: str
    size: tuple[int, int] = (768, 768)
    can_reclose: bool = False

CHESTS: dict[str, ChestDef] = {
    "wooden": ChestDef(
        name="Wooden Chest",
        closed_tex_path="sprites/chest_closed.png",
        open_tex_path="sprites/chest_opened.png",
    ),
    "military": ChestDef(
        name="Military Crate",
        closed_tex_path="sprites/chest_closed.png",
        open_tex_path="sprites/chest_opened.png",
        can_reclose=True,
    ),
}
