"""Colisiones AABB simples (separación en X / Y) y filtrado por `passable`."""

from collections.abc import Iterable

import pygame


def is_traversable(obj) -> bool:
    """True = atravesable (no bloquea); por defecto True si no tiene la propiedad."""
    return bool(getattr(obj, "passable", True))


def resolve_move_hitbox(
    hitbox: pygame.Rect,
    dx: int,
    dy: int,
    solids: list[pygame.Rect],
) -> None:
    """
    Mueve `hitbox` por (dx, dy) y evita solaparse con rectángulos sólidos.
    Resolución por ejes: primero X, luego Y (típico en vista cenital).
    """
    if dx:
        hitbox.x += dx
        for solid in solids:
            if hitbox.colliderect(solid):
                if dx > 0:
                    hitbox.right = solid.left
                else:
                    hitbox.left = solid.right

    if dy:
        hitbox.y += dy
        for solid in solids:
            if hitbox.colliderect(solid):
                if dy > 0:
                    hitbox.bottom = solid.top
                else:
                    hitbox.top = solid.bottom


def solid_rects_from_objects(objects: Iterable) -> list[pygame.Rect]:
    """
    Rectángulos de colisión de objetos no atravesables.
    Acepta `pygame.Rect` (siempre sólido) u objetos con `rect` y `passable`.
    """
    out: list[pygame.Rect] = []
    for obj in objects:
        if isinstance(obj, pygame.Rect):
            out.append(obj.copy())
            continue
        if is_traversable(obj):
            continue
        if hasattr(obj, "rect") and obj.rect is not None:
            out.append(obj.rect.copy())
    return out
