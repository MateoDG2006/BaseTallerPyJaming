from dataclasses import dataclass

import pygame


@dataclass(frozen=True)
class InputConfig:
    """Default keyboard/mouse bindings for gameplay interactions."""

    move_up: int = pygame.K_w
    move_down: int = pygame.K_s
    move_left: int = pygame.K_a
    move_right: int = pygame.K_d
    jump: int = pygame.K_SPACE
    attack: int = pygame.K_f
    interact: int = pygame.K_e
    dash: int = pygame.K_LSHIFT
    pause: int = pygame.K_ESCAPE
    open_inventory: int = pygame.K_i
    toggle_collision_debug: int = pygame.K_F3

    mouse_attack: int = 1  # Left click
    mouse_secondary: int = 3  # Right click
