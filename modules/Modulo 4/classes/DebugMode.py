import pygame


class HitboxRect:
    """Resuelve el rectángulo de colisión/hitbox de un objeto del juego."""

    @staticmethod
    def for_object(obj) -> pygame.Rect | None:
        """Usa `rect` si existe; si no, construye desde x, y, width, height."""
        if hasattr(obj, "rect") and obj.rect is not None:
            return obj.rect.copy()
        if all(hasattr(obj, attr) for attr in ("x", "y", "width", "height")):
            return pygame.Rect(obj.x, obj.y, obj.width, obj.height)
        return None


class CollisionDebugRenderer:
    """Dibuja contornos de hitbox sobre una superficie."""

    @staticmethod
    def draw(
        surface: pygame.Surface,
        *objects,
        color: tuple[int, int, int] = (255, 0, 0),
        line_width: int = 2,
    ) -> None:
        for obj in objects:
            rect = HitboxRect.for_object(obj)
            if rect is not None:
                pygame.draw.rect(surface, color, rect, width=line_width)


class CollisionDebugMode:
    """Estado del modo debug de colisiones (p. ej. alternar con F3)."""

    COLOR_ENTITIES = (255, 60, 60)
    COLOR_WALLS = (90, 220, 255)

    def __init__(self) -> None:
        self.enabled = False

    def toggle(self) -> None:
        self.enabled = not self.enabled

    def draw_overlay(
        self,
        surface: pygame.Surface,
        *objects,
        wall_objects: tuple | list | None = None,
    ) -> None:
        if not self.enabled:
            return
        CollisionDebugRenderer.draw(surface, *objects, color=self.COLOR_ENTITIES)
        if wall_objects:
            CollisionDebugRenderer.draw(surface, *wall_objects, color=self.COLOR_WALLS)
