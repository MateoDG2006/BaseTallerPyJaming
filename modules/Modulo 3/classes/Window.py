# pylint: disable=no-member
import pygame

from classes.Controls import InputController
from classes.Player import Player
from classes.UI import MainUIs
from classes.Props.Chest import Chest


class BaseWindow:
    def __init__(self, window_name, window_height, window_width, window_icon):
        #Caracteristicas de la ventana
        self.window_name = window_name
        self.window_width = window_width
        self.window_height = window_height
        self.window_icon = window_icon

        #Crear la ventana
        self.window = pygame.display.set_mode((self.window_width, self.window_height), pygame.RESIZABLE)
        pygame.display.set_caption(self.window_name)
        if self.window_icon:
            pygame.display.set_icon(self.window_icon)
        
        #Crear el reloj para ejecutar el juego a 60fps
        self.clock = pygame.time.Clock()
        self.running = True
    
    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False


# Clase hija de BaseWindow
class MyWindow(BaseWindow):
    window_name = "Mi ventana"
    window_height = 720
    window_width = 720
    
    try:
        window_icon = pygame.image.load(r"resources\icono\logo-eurus_ico.jpg")
    except Exception as e:
        print(f"Error al cargar el icono: {e}")
        window_icon = None
    
    # Constructor de la clase hija
    def __init__(self):
        super().__init__(self.window_name, self.window_height, self.window_width, self.window_icon)

        self.player = Player(100, 100, 100, 100)
        self.chest = Chest(300, 260, 64, 64)
        self.interactables = [self.chest]
        self.player.set_interactables(self.interactables)
        self.input_controller = InputController()
    
    # Metodo para actualizar el estado del juego
    def update(self):
        pass

    # Metodo para dibujar el juego
    def draw(self):
        self.window.fill((0, 0, 0))
        self.chest.draw(self.window)
        self.player.draw(self.window)
        self.input_controller.draw_collision_debug_overlay(self.window, self.player, self.chest)

    def run(self):
        while self.running:
            events = pygame.event.get()
            interactions = self.input_controller.read(events)

            if interactions.quit_requested:
                self.running = False
                continue

            if interactions.pause_pressed:
                MainUIs(self).run()
                if not self.running:
                    continue
            
            self.update()
            self.player.update(interactions)
            self.chest.update(interactions)
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)