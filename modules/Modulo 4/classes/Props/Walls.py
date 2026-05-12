import pygame

from classes.Animations import FloorAnimations, WallsAnimations
from constants.AnimationsNames import CornerAnim, FloorAnim, WallAnim

_TILE_LOGICAL = 16
_SCALE = 4
CELL_PX = _TILE_LOGICAL * _SCALE


class Wall:
    """Segmento de muro: `wall_top_*`, `wall_bottom_*` o laterales `wall_side_l` / `wall_side_r`."""

    def __init__(self, x, y, variant=WallAnim.TOP_PLAIN):
        self.passable = False
        self.x = x
        self.y = y
        self.variant = variant
        self.width = _TILE_LOGICAL
        self.height = _TILE_LOGICAL
        self.animations = WallsAnimations(_TILE_LOGICAL, _TILE_LOGICAL, _SCALE)
        self.current_animation = variant
        display_w = self.width * _SCALE
        display_h = self.height * _SCALE
        self.rect = pygame.Rect(x, y, display_w, display_h)

    def update(self):
        if self.animations:
            self.animations.update(self.current_animation)

    def draw(self, window):
        self.rect.topleft = (self.x, self.y)
        if self.animations:
            self.animations.draw(window, self.current_animation, self.x, self.y)


class CornerWall:
    """Esquina: `corner_topL`, `corner_topR`, `corner_botL`, `corner_botR`."""

    def __init__(self, x, y, variant=CornerAnim.TOP_LEFT):
        self.passable = False
        self.x = x
        self.y = y
        self.variant = variant
        self.width = _TILE_LOGICAL
        self.height = _TILE_LOGICAL
        self.animations = WallsAnimations(_TILE_LOGICAL, _TILE_LOGICAL, _SCALE)
        self.current_animation = variant
        display_w = self.width * _SCALE
        display_h = self.height * _SCALE
        self.rect = pygame.Rect(x, y, display_w, display_h)

    def update(self):
        if self.animations:
            self.animations.update(self.current_animation)

    def draw(self, window):
        self.rect.topleft = (self.x, self.y)
        if self.animations:
            self.animations.draw(window, self.current_animation, self.x, self.y)


class Floor:
    """Celda de suelo: `floor_plain`, `floor_cracked` o `floor_debris` (fila 7 del tileset)."""

    def __init__(self, x, y, variant=FloorAnim.PLAIN):
        self.passable = True
        self.x = x
        self.y = y
        self.variant = variant
        self.width = _TILE_LOGICAL
        self.height = _TILE_LOGICAL
        self.animations = FloorAnimations(_TILE_LOGICAL, _TILE_LOGICAL, _SCALE)
        self.current_animation = variant
        display_w = self.width * _SCALE
        display_h = self.height * _SCALE
        self.rect = pygame.Rect(x, y, display_w, display_h)

    def update(self):
        if self.animations:
            self.animations.update(self.current_animation)

    def draw(self, window):
        self.rect.topleft = (self.x, self.y)
        if self.animations:
            self.animations.draw(window, self.current_animation, self.x, self.y)
