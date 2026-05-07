from dataclasses import dataclass, field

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

    mouse_attack: int = 1  # Left click
    mouse_secondary: int = 3  # Right click


@dataclass
class InputSnapshot:
    """Frame-level input state to drive player/UI logic."""

    horizontal: int = 0
    vertical: int = 0
    mouse_pos: tuple[int, int] = (0, 0)

    pause_pressed: bool = False
    jump_pressed: bool = False
    attack_pressed: bool = False
    interact_pressed: bool = False
    inventory_pressed: bool = False

    primary_mouse_pressed: bool = False
    secondary_mouse_pressed: bool = False
    quit_requested: bool = False


@dataclass
class InteractionContext:
    """
    Reusable interaction payload for future systems:
    dialogs, pickups, menus, combat actions, etc.
    """

    action_name: str
    world_position: tuple[int, int] | None = None
    target_id: str | None = None
    metadata: dict = field(default_factory=dict)


class InputController:
    """Centralized reader for keyboard/mouse interactions."""

    def __init__(self, config: InputConfig | None = None):
        self.config = config or InputConfig()

    def read(self, events: list[pygame.event.Event]) -> InputSnapshot:
        keys = pygame.key.get_pressed()
        snapshot = InputSnapshot(
            horizontal=int(keys[self.config.move_right]) - int(keys[self.config.move_left]),
            vertical=int(keys[self.config.move_down]) - int(keys[self.config.move_up]),
            mouse_pos=pygame.mouse.get_pos(),
        )

        for event in events:
            if event.type == pygame.QUIT:
                snapshot.quit_requested = True
            elif event.type == pygame.KEYDOWN:
                if event.key == self.config.pause:
                    snapshot.pause_pressed = True
                elif event.key == self.config.jump:
                    snapshot.jump_pressed = True
                elif event.key == self.config.attack:
                    snapshot.attack_pressed = True
                elif event.key == self.config.interact:
                    snapshot.interact_pressed = True
                elif event.key == self.config.open_inventory:
                    snapshot.inventory_pressed = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == self.config.mouse_attack:
                    snapshot.primary_mouse_pressed = True
                elif event.button == self.config.mouse_secondary:
                    snapshot.secondary_mouse_pressed = True

        return snapshot

    def is_moving(self, snapshot: InputSnapshot) -> bool:
        return snapshot.horizontal != 0 or snapshot.vertical != 0

    def movement_delta(self, snapshot: InputSnapshot, speed: int) -> tuple[int, int]:
        return snapshot.horizontal * speed, snapshot.vertical * speed


class MouseController:
    """Centralized mouse helper for hover/click interactions."""

    def get_position(self) -> tuple[int, int]:
        return pygame.mouse.get_pos()

    def is_primary_pressed(self, events: list[pygame.event.Event], button: int = 1) -> bool:
        return any(
            event.type == pygame.MOUSEBUTTONDOWN and event.button == button
            for event in events
        )

    def is_cursor_over_target(self, target, mouse_pos: tuple[int, int] | None = None) -> bool:
        if mouse_pos is None:
            mouse_pos = self.get_position()

        if hasattr(target, "rect"):
            return target.rect.collidepoint(mouse_pos)

        if all(hasattr(target, attr) for attr in ("x", "y", "width", "height")):
            target_rect = pygame.Rect(target.x, target.y, target.width, target.height)
            return target_rect.collidepoint(mouse_pos)

        return False
