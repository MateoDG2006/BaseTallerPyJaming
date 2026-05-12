from collections.abc import Callable

import pygame

from classes.Animations import ChestAnimations
from classes.Interactions import BaseInteraction
from constants.AnimationsNames import ChestAnim
from constants.InteractionTypes import InteractionTypes


class ChestInteraction(BaseInteraction):
    def __init__(self, chest: "Chest"):
        super().__init__()
        self.chest = chest

    def interaction_handlers(self) -> dict[str, Callable[[], None]]:
        return {
            InteractionTypes.OPEN: self.open,
            InteractionTypes.CLOSE: self.close,
            InteractionTypes.INTERACT: self.use_default,
        }

    def open(self):
        self.chest.is_open = True
        self.chest.current_animation = ChestAnim.OPEN
        self.interaction_data = {"is_open": True}

    def close(self):
        self.chest.is_open = False
        self.chest.current_animation = ChestAnim.CLOSED
        self.interaction_data = {"is_open": False}

    def use_default(self):
        """Acción por defecto (p. ej. tecla E): alternar cofre."""
        if self.chest.is_open:
            self.close()
        else:
            self.open()
        print("Interactuando con un cofre...")


class Chest:
    def __init__(self, x, y, width, height):
        self.passable = True
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.interaction = ChestInteraction(self)
        self.animations = ChestAnimations(width, height, 10)
        self.current_animation = ChestAnim.CLOSED
        self.is_open = False
        self.is_interacting = False
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.max_health = 30
        self.health = self.max_health

    def take_damage(self, damage: int) -> None:
        if damage <= 0:
            return
        self.health = max(0, self.health - damage)
        if self.health <= 0:
            print("El cofre ha sido destruido.")
        else:
            print(f"Cofre recibe {damage} de daño ({self.health}/{self.max_health} HP).")

    def update(self, interactions=None):
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.interaction.is_interacting = False
        if self.animations:
            self.animations.update(self.current_animation)

    def draw(self, window):
        # Intentar dibujar animación; si falla, usar fallback visual.
        if self.animations and hasattr(self.animations, "draw"):
            was_drawn = self.animations.draw(window, self.current_animation, self.x, self.y, 1)
            if was_drawn:
                return
        color = (180, 130, 60) if not self.is_open else (220, 180, 90)
        pygame.draw.rect(window, color, self.rect, border_radius=6)
