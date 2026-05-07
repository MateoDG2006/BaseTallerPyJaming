import json
from pathlib import Path

import pygame

_PLAYER_ANIMATIONS_JSON = r"modules/Modulo 2/json/PlayerAnimations.json"
_PROPS_ANIMATIONS_JSON = r"modules/Modulo 3/json/PropsAnimation.json"

class BaseAnimation:
    def __init__(self, name, sheet_path, frames_per_strip, width, height, scale):
        self.name = name
        self.frames_per_strip = frames_per_strip
        self.width = width
        self.height = height
        self.scale = scale

        self.sheet = pygame.image.load(Path(sheet_path)).convert_alpha()
        self.animation_frames = self._split_horizontal_strip(self.sheet)

        self.current_frame = 0
        self.last_update = 0
        self.frame_duration_ms = 100

    def _split_horizontal_strip(self, sheet_surface):
        width_px, height_px = sheet_surface.get_size()
        frame_width = width_px // self.frames_per_strip
        frames = []
        for i in range(self.frames_per_strip):
            canvas_rect = pygame.Rect(i * frame_width, 0, frame_width, height_px)
            frame = sheet_surface.subsurface(canvas_rect).copy()
            frames.append(pygame.transform.scale(frame, (self.width * self.scale, self.height * self.scale)))
        return frames

    def tick(self):
        if not self.animation_frames:
            return
        now = pygame.time.get_ticks() # 0 - 1000 ms
        if now - self.last_update > self.frame_duration_ms: # 250ms - 100 ms -> 150ms > 100 tenemos que cambiar de frame porque ya pasaron 100ms
            self.current_frame = (self.current_frame + 1) % len(self.animation_frames)
            self.last_update = now

    def draw(self, window, x, y):
        if not self.animation_frames:
            return
        window.blit(self.animation_frames[self.current_frame], (x, y))


class PlayerAnimations:
    def __init__(self, width, height, scale):
        self._width = width
        self._height = height
        self._scale = scale
        self.animation_json_path = Path(_PLAYER_ANIMATIONS_JSON)
        self.animations = self._load_animations()
        self.starting_animation = "idle"

    def _load_animations(self):
        animations = []
        if not self.animation_json_path.is_file():
            print(f"No se encontró el JSON de animaciones: {self.animation_json_path}")
            return animations
        with open(self.animation_json_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        for entry in data:
            try:
                animations.append(
                    BaseAnimation(
                        entry["name"],
                        entry["sheet"],
                        entry["frames_per_strip"],
                        self._width,
                        self._height,
                        self._scale,
                    )
                )
            except (pygame.error, OSError, KeyError, ValueError, ZeroDivisionError) as err:
                print(f"Omitiendo animación {entry.get('name', '?')}: {err}")
        return animations

    def get_animation(self, name):
        for animation in self.animations:
            if animation.name == name:
                return animation
        return None
 
    def _resolve_animation(self, requested_name):
        anim = self.get_animation(requested_name)
        if anim is None:
            anim = self.get_animation(self.starting_animation)
        return anim

    def update(self, requested_name):
        anim = self._resolve_animation(requested_name)
        if anim is not None:
            anim.tick()
        return anim

    def draw(self, window, requested_name, x, y, direction):
        anim = self._resolve_animation(requested_name)
        if anim is None:
            return False

        frame = anim.animation_frames[anim.current_frame]
        if direction == -1:
            frame = pygame.transform.flip(frame, True, False)
        # Tamano en pantalla del frame (igual que en BaseAnimation al escalar).
        vw = self._width * self._scale
        vh = self._height * self._scale
        # Pies en la base del MISMO rectangulo que ocupa el sprite escalado.
        # Si aqui usaras solo _width/_height logicos, al subir scale el centro inferior
        # queda mal y el personaje se corre hacia un lado (como una esquina).
        dest = frame.get_rect(midbottom=(x + vw // 2, y + vh))
        window.blit(frame, dest)
        return True


class ChestAnimations:
    def __init__(self, width, height, scale):
        self._width = width
        self._height = height
        self._scale = scale
        self.animation_json_path = Path(_PROPS_ANIMATIONS_JSON)
        self.animations = self._load_animations()
        self.starting_animation = "closed"

    def _load_animations(self):
        animations = []
        if not self.animation_json_path.is_file():
            print(f"No se encontró el JSON de animaciones: {self.animation_json_path}")
            return animations
        with open(self.animation_json_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        for entry in data["chest_animations"]:
            try:
                animations.append(
                    BaseAnimation(
                        entry["name"],
                        entry["sheet"],
                        entry["frames_per_strip"],
                        self._width,
                        self._height,
                        self._scale,
                    )
                )
            except (pygame.error, OSError, KeyError, ValueError, ZeroDivisionError) as err:
                print(f"Omitiendo animación {entry.get('name', '?')}: {err}")
        return animations

    def get_animation(self, name):
        for animation in self.animations:
            if animation.name == name:
                return animation
        return None

    def _resolve_animation(self, requested_name):
        anim = self.get_animation(requested_name)
        if anim is None:
            anim = self.get_animation(self.starting_animation)
        return anim

    def update(self, requested_name):
        anim = self._resolve_animation(requested_name)
        if anim is not None:
            anim.tick()
        return anim

    def draw(self, window, requested_name, x, y, _direction=1):
        anim = self._resolve_animation(requested_name)
        if anim is None:
            return False
        frame = anim.animation_frames[anim.current_frame]
        # Escala desde el centro del slot logico (x,y,w,h): el pivot no se mueve al
        # cambiar scale; el sprite crece hacia los lados en lugar de salir solo hacia
        # abajo/derecha como con topleft.
        cx = x + self._width // 2
        cy = y + self._height // 2
        dest = frame.get_rect(center=(cx, cy))
        window.blit(frame, dest)
        return True