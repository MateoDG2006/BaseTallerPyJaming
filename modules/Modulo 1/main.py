# pylint: disable=no-member
import pygame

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
        window_icon = pygame.image.load("resources\icono\logo-eurus_ico.jpg")
    except Exception as e:
        print(f"Error al cargar el icono: {e}")
        window_icon = None
    
    # Constructor de la clase hija
    def __init__(self):
        super().__init__(self.window_name, self.window_height, self.window_width, self.window_icon)
        
        # Posicion inicial del jugador
        self.x = 100
        self.y = 100
        self.speed = 3
    
    # Metodo para actualizar el estado del juego
    def update(self):
        # Actualizar la posicion del jugador
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]: # W - Arriba
            self.y -= self.speed
        if keys[pygame.K_s]: # S - Abajo
            self.y += self.speed
        if keys[pygame.K_a]: # A - Izquierda
            self.x -= self.speed
        if keys[pygame.K_d]: # D - Derecha
            self.x += self.speed
        
        if keys[pygame.K_PLUS]:
            print("Speed +1")
            self.speed += 1
        if keys[pygame.K_MINUS]:
            print("Speed -1")
            self.speed -= 1
    
    # Metodo para dibujar el juego
    def draw(self):
        self.window.fill((0, 0, 0)) # Llenar la ventana con negro

        pygame.draw.rect(self.window, (255, 0, 0), (self.x, self.y, 100, 100)) # Dibujar el jugador

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)


pygame.init()

my_window = MyWindow()
my_window.run()
pygame.quit()