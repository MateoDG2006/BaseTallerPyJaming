# pylint: disable=no-member
import pygame
from classes.Animations import PlayerAnimations
from classes.Controls import InputSnapshot, MouseController
from constants.InteractionTypes import InteractionTypes


class Player:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y

        self.width = width
        self.height = height
        
        self.player_animations = PlayerAnimations(width, height, 5)
        self.current_animation = "idle"
        
        self.direction = 1 # 1 = derecha, -1 = izquierda
        self.speed = 1
        self.mouse_controller = MouseController()
        self.interactables = []

    def set_interactables(self, interactables):
        self.interactables = interactables or []

    def update(self, interactions: InputSnapshot | None = None):
        self._move(interactions)
        self._update_interactions(interactions)
        self.player_animations.update(self.current_animation)

    def draw(self, window):
        was_drawn = self.player_animations.draw(
            window,
            self.current_animation,
            self.x,
            self.y,
            self.direction,
        )
        if not was_drawn:
            pygame.draw.rect(
                window, (200, 60, 60), (self.x, self.y, self.width, self.height)
            )

    def _move(self, interactions: InputSnapshot | None = None):
        if interactions is None:
            keys = pygame.key.get_pressed()
            horizontal = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
            vertical = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
        else:
            horizontal = interactions.horizontal
            vertical = interactions.vertical

        dx = horizontal * self.speed
        dy = vertical * self.speed

        if horizontal < 0:
            self.direction = -1
        elif horizontal > 0:
            self.direction = 1

        self.x += dx
        self.y += dy
        if dx != 0 or dy != 0:
            self.current_animation = "walk"
        else:
            self.current_animation = "idle"

    def interact(self, target, interactions: InputSnapshot | None = None):
        if target is None or not hasattr(target, "interaction"):
            return False

        if interactions is None:
            keys = pygame.key.get_pressed()
            interact_pressed = keys[pygame.K_e]
            mouse_pos = pygame.mouse.get_pos()
        else:
            interact_pressed = interactions.interact_pressed
            mouse_pos = interactions.mouse_pos

        if interact_pressed and self.mouse_controller.is_cursor_over_target(target, mouse_pos):
            target.interaction.interact(InteractionTypes.INTERACT)

        return target.interaction.is_interacting

    def _update_interactions(self, interactions: InputSnapshot | None):
        if not self.interactables:
            return
        for target in self.interactables:
            self.interact(target, interactions)