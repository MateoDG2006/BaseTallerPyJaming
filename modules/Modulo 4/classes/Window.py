# pylint: disable=no-member
import pygame

from classes.Collisions import solid_rects_from_objects
from classes.Controls import InputController
from classes.Player import Player
from classes.UI import MainUIs
from classes.Dummy.Enemy import DummyEnemy
from classes.Props.Chest import Chest
from classes.Props.Room import DungeonRoom
from classes.Props.Walls import CELL_PX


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

        interior_cols, interior_rows = 9, 7
        tw, th = interior_cols + 2, interior_rows + 2
        room_px_w, room_px_h = tw * CELL_PX, th * CELL_PX
        room_x = (self.window_width - room_px_w) // 2
        room_y = (self.window_height - room_px_h) // 2

        self.room = DungeonRoom(room_x, room_y, interior_cols, interior_rows)

        inner_left = room_x + CELL_PX
        inner_top = room_y + CELL_PX
        player_x = inner_left + (interior_cols * CELL_PX) // 2 - 50
        player_y = inner_top + (interior_rows * CELL_PX) // 2 - 50
        self.player = Player(player_x, player_y, 100, 100)

        self.chest = Chest(inner_left + 2 * CELL_PX, inner_top + 2 * CELL_PX, 64, 64)
        self.dummy_enemy = DummyEnemy(
            inner_left + 5 * CELL_PX,
            inner_top + 3 * CELL_PX,
            48,
            48,
        )
        self.interactables = [self.chest, self.dummy_enemy]
        self.player.set_interactables(self.interactables)
        self.player.set_attack_targets(self.interactables)
        self.player.set_contact_hazards([self.dummy_enemy])
        self.input_controller = InputController()
    
    # Metodo para actualizar el estado del juego
    def update(self):
        pass

    # Metodo para dibujar el juego
    def draw(self):
        self.window.fill((18, 12, 28))
        self.room.draw(self.window)
        self.chest.draw(self.window)
        self.dummy_enemy.draw(self.window)
        self.player.draw(self.window)
        self.input_controller.draw_collision_debug_overlay(
            self.window,
            self.player,
            self.chest,
            self.dummy_enemy,
            wall_objects=self.room.border,
        )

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
            self.room.update()
            collision_solids = solid_rects_from_objects(self.room.border + [self.chest])
            self.player.update(interactions, collision_solids)
            self.chest.update(interactions)
            self.dummy_enemy.update(interactions)
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)


class GravityTestWindow(BaseWindow):
    window_name = "Gravity Test"
    window_height = 720
    window_width = 720
    
    try:
        window_icon = pygame.image.load(r"resources\icono\logo-eurus_ico.jpg")
    except Exception as e:
        print(f"Error al cargar el icono: {e}")
        window_icon = None
    
    def __init__(self):
        pass