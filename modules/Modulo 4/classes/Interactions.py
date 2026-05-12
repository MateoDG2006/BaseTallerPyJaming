from collections.abc import Callable
from typing import TYPE_CHECKING

import pygame

from constants.InteractionTypes import InteractionTypes
from classes.Controls import InputSnapshot
from constants.PlayerInteractionControls import InputConfig

if TYPE_CHECKING:
    from classes.Dummy.Enemy import DummyEnemy

class BaseInteraction:
    """
    Interacciones identificadas por strings (p. ej. InteractionTypes.OPEN).
    Cada subclase define el mapa acción → método en `interaction_handlers()`.
    """

    def __init__(self):
        self.interaction_type: str | None = None
        self.interaction_data: dict = {}
        self.is_interacting = False

    def interaction_handlers(self) -> dict[str, Callable[[], None]]:
        """Override: devuelve { nombre_acción_string: método_sin_args }."""
        return {}

    def interact(self, action: str | None = None) -> bool:
        """
        Ejecuta la acción solicitada. Si `action` es None, usa la acción genérica INTERACT.
        Devuelve True si existía un manejador para esa acción.
        """
        resolved = action if action is not None else InteractionTypes.INTERACT
        handlers = self.interaction_handlers()
        handler = handlers.get(resolved)
        if handler is None:
            self.is_interacting = False
            return False

        self.is_interacting = True
        self.interaction_type = resolved
        handler()
        return True

    def get_interaction_type(self):
        return self.interaction_type

    def get_interaction_data(self):
        return self.interaction_data

    def set_interaction_type(self, interaction_type):
        self.interaction_type = interaction_type

    def set_interaction_data(self, interaction_data):
        self.interaction_data = interaction_data


class DummyEnemyInteraction(BaseInteraction):
    """Inspección y uso genérico (tecla E con cursor sobre el enemigo maniquí)."""

    def __init__(self, enemy: "DummyEnemy"):
        super().__init__()
        self.enemy = enemy

    def interaction_handlers(self) -> dict[str, Callable[[], None]]:
        return {
            InteractionTypes.INTERACT: self.on_interact,
            InteractionTypes.LOOK: self.on_look,
        }

    def on_look(self):
        if self.enemy.is_dead:
            msg = "Restos del maniquí. Ya no se mueve."
        else:
            msg = "Un enemigo de entrenamiento: no se mueve, pero puede recibir daño."
        self.interaction_data = {"message": msg}
        print(msg)

    def on_interact(self):
        if self.enemy.is_dead:
            msg = "Solo quedan huesos sueltos."
        else:
            msg = "El maniquí permanece quieto, como si te retara a golpearlo."
        self.interaction_data = {"message": msg}
        print(msg)


class PlayerInteraction:
    """Lectura de entrada orientada al jugador (movimiento, sprint, etc.)."""

    def __init__(self, config: InputConfig | None = None):
        self.config = config or InputConfig()
        self._attack_key_held = False

    def read_movement_input(
        self, interactions: InputSnapshot | None
    ) -> tuple[int, int, bool]:
        """
        Devuelve (horizontal, vertical, run_held).
        Si no hay snapshot, lee teclado con `InputConfig`.
        """
        if interactions is None:
            keys = pygame.key.get_pressed()
            horizontal = int(keys[self.config.move_right]) - int(keys[self.config.move_left])
            vertical = int(keys[self.config.move_down]) - int(keys[self.config.move_up])
            run_held = bool(keys[self.config.dash])
        else:
            horizontal = interactions.horizontal
            vertical = interactions.vertical
            run_held = interactions.run_held
        return horizontal, vertical, run_held
    
    def consume_attack_pressed(self, interactions: InputSnapshot | None) -> bool:
        """
        True solo en el frame del ataque (tecla F o clic izquierdo en el snapshot).
        Sin snapshot, detecta flanco de subida de la tecla de ataque.
        """
        if interactions is not None:
            return bool(
                interactions.attack_pressed or interactions.primary_mouse_pressed
            )
        keys = pygame.key.get_pressed()
        held = bool(keys[self.config.attack])
        pressed = held and not self._attack_key_held
        self._attack_key_held = held
        return pressed