"""Nombres de animación alineados con PlayerAnimations.json y PropsAnimation.json."""


class PlayerAnim:
    IDLE = "idle"
    WALK = "walk"
    ATTACK = "attack"
    DEATH = "death"
    HIT = "hit"
    JUMP = "jump"


class ChestAnim:
    OPEN = "open"
    CLOSED = "closed"


class EnemyAnim:
    IDLE = "idle"
    HIT = "hit"
    DEATH = "death"


class WallAnim:
    TOP_PLAIN = "wall_top_plain"
    TOP_CRACKED = "wall_top_cracked"
    BOTTOM_PLAIN = "wall_bottom_plain"
    BOTTOM_CRACKED = "wall_bottom_cracked"
    SIDE_L = "wall_side_l"
    SIDE_R = "wall_side_r"


class CornerAnim:
    TOP_LEFT = "corner_topL"
    TOP_RIGHT = "corner_topR"
    BOT_LEFT = "corner_botL"
    BOT_RIGHT = "corner_botR"


class FloorAnim:
    PLAIN = "floor_plain"
    CRACKED = "floor_cracked"
    DEBRIS = "floor_debris"
