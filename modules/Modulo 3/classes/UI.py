import pygame
from constants.ButtonAction import ButtonAction

class BaseButton:
    def __init__(self, x, y, width, height, text, color, text_color, action):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.color = color
        self.text_color = text_color
        self.action = action

    def draw(self, window):
        pygame.draw.rect(window, self.color, (self.x, self.y, self.width, self.height), border_radius=8)
        pygame.draw.rect(window, (30, 30, 30), (self.x, self.y, self.width, self.height), 2, border_radius=8)
        font = pygame.font.SysFont("Arial", 22)
        text = font.render(self.text, True, self.text_color)
        text_rect = text.get_rect(center=(self.x + self.width / 2, self.y + self.height / 2))
        window.blit(text, text_rect)
    
    def is_clicked(self, mouse_pos):
        return self.x < mouse_pos[0] < self.x + self.width and self.y < mouse_pos[1] < self.y + self.height
    
    def function(self):
        return self.action

class PauseMenu:
    def __init__(self, window):
        self.window = window
        self.window_surface = window.window if hasattr(window, "window") else window
        window_width, window_height = self.window_surface.get_size()

        self.overlay = pygame.Surface((window_width, window_height), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 170))

        self.result_action = None
        self.running = False

        button_width = 220
        button_height = 56
        spacing = 20
        top = (window_height - (button_height * 3 + spacing * 2)) // 2
        left = (window_width - button_width) // 2

        self.buttons = [
            BaseButton(
                left,
                top,
                button_width,
                button_height,
                "Resume",
                (245, 245, 245),
                (20, 20, 20),
                ButtonAction.RESUME,
            ),
            BaseButton(
                left,
                top + button_height + spacing,
                button_width,
                button_height,
                "Main Menu",
                (245, 245, 245),
                (20, 20, 20),
                ButtonAction.MAIN_MENU,
            ),
            BaseButton(
                left,
                top + (button_height + spacing) * 2,
                button_width,
                button_height,
                "Quit",
                (220, 70, 70),
                (255, 255, 255),
                ButtonAction.QUIT,
            ),
        ]
    
    def draw(self):
        self.window_surface.blit(self.overlay, (0, 0))
        for button in self.buttons:
            button.draw(self.window_surface)
        pygame.display.flip()
    
    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.result_action = ButtonAction.QUIT
                self.running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.result_action = ButtonAction.RESUME
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = pygame.mouse.get_pos()
                for button in self.buttons:
                    if button.is_clicked(mouse_pos):
                        self.result_action = button.function()
                        self.running = False
                        break
    
    def run(self):
        self.running = True
        self.result_action = None
        while self.running:
            self.update()
            self.draw()
        self._handle_action()
        return self.result_action

    def _handle_action(self):
        if self.result_action in (None, ButtonAction.RESUME):
            return
        if self.result_action == ButtonAction.MAIN_MENU:
            # Base para integrar navegación a menú principal más adelante.
            print("Volver al menu principal (pendiente de integrar).")
            return
        if self.result_action == ButtonAction.QUIT and hasattr(self.window, "running"):
            self.window.running = False

#Clase para cargar todas las interfaces en el juego
class MainUIs:
    def __init__(self, window):
        self.window = window
        self.pause_menu = PauseMenu(window)
    
    def run(self):
        self.pause_menu.run()