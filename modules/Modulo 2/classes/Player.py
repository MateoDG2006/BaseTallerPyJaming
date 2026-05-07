# pylint: disable=no-member
import pygame
from classes.Animations import PlayerAnimations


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

    def update(self):
        self._move()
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

    def _move(self):
        keys = pygame.key.get_pressed()
        dx = dy = 0
        if keys[pygame.K_w]:
            dy -= self.speed
        if keys[pygame.K_s]:
            dy += self.speed
        if keys[pygame.K_a]:
            dx -= self.speed
            self.direction = -1
        if keys[pygame.K_d]:
            dx += self.speed
            self.direction = 1
        self.x += dx
        self.y += dy
        if dx != 0 or dy != 0:
            self.current_animation = "walk"
        else:
            self.current_animation = "idle"
