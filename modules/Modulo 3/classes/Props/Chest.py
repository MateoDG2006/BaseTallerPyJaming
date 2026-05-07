from classes.Animations import ChestAnimations
from classes.Controls import InputSnapshot
import pygame

class ChestInteraction:
    def __init__(self, chest):
        self.chest = chest
        self.is_interacting = False
        self.is_open = False

    def interact(self):
        self.is_interacting = True
        self.is_open = not self.is_open
        self.chest.is_open = self.is_open
        self.chest.current_animation = "open" if self.is_open else "closed"
        print("Interactuando con un cofre...")

class Chest:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.interaction = ChestInteraction(self)
        self.animations = ChestAnimations(width, height, 10)
        self.current_animation = "closed"
        self.is_open = False
        self.is_interacting = False
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def update(self, interactions: InputSnapshot | None = None):
        scale = getattr(self.animations, "_scale", 1)
        vw = self.width * scale
        vh = self.height * scale
        cx = self.x + self.width // 2
        cy = self.y + self.height // 2
        self.rect = pygame.Rect(0, 0, vw, vh)
        self.rect.center = (cx, cy)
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