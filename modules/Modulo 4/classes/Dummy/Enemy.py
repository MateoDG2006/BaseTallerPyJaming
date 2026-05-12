# pylint: disable=no-member
import pygame

from classes.Animations import EnemyAnimations
from classes.Interactions import DummyEnemyInteraction
from constants.AnimationsNames import EnemyAnim


class DummyEnemy:
    """Enemigo estático: idle, reacción al daño y muerte con animaciones."""

    # Celdas nativas de las tiras en `EnemyAnimations.json` (more_enemys skeleton2).
    _SPRITE_CELL = 32

    def __init__(self, x, y, width, height, *, anim_scale: int = 5):
        self.passable = True
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.animations = EnemyAnimations(self._SPRITE_CELL, self._SPRITE_CELL, anim_scale)
        self.current_animation = EnemyAnim.IDLE
        self.interaction = DummyEnemyInteraction(self)
        self.max_health = 30
        self.health = self.max_health
        self.is_dead = False
        self._recovering_from_hit = False
        # Daño al jugador al solaparse (Player._update_contact_hazards).
        self.contact_damage = 10

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def take_damage(self, damage: int) -> None:
        if damage <= 0 or self.is_dead:
            return
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.is_dead = True
            self._recovering_from_hit = False
            self.current_animation = EnemyAnim.DEATH
            self.animations.reset_animation(EnemyAnim.DEATH)
        else:
            self.current_animation = EnemyAnim.HIT
            self.animations.reset_animation(EnemyAnim.HIT)
            self._recovering_from_hit = True

    def update(self, _interactions=None):
        self.interaction.is_interacting = False
        self.animations.update(self.current_animation)

        if self.is_dead:
            return

        if self._recovering_from_hit and self.current_animation == EnemyAnim.HIT:
            if self.animations.played_through(EnemyAnim.HIT):
                self.current_animation = EnemyAnim.IDLE
                self._recovering_from_hit = False
                self.animations.reset_animation(EnemyAnim.HIT)

    def draw(self, window):
        if self.animations and self.animations.animations:
            self.animations.draw_centered(
                window,
                self.current_animation,
                float(self.rect.centerx),
                float(self.rect.centery),
            )
        else:
            color = (60, 60, 70) if self.is_dead else (140, 50, 50)
            pygame.draw.rect(window, color, self.rect, border_radius=4)
