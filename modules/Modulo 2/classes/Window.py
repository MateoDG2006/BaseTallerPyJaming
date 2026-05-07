# pylint: disable=no-member
import pygame

from classes.Player import Player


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
    
    # Metodo para actualizar el estado del juego
    def update(self):
        pass

    # Metodo para dibujar el juego
    def draw(self):
        self.window.fill((0, 0, 0))
        self.player.draw(self.window)

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.update()
            self.player.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)