from collections.abc import Callable

from constants.InteractionTypes import InteractionTypes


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
