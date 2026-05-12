import json
from pathlib import Path

import pygame

from constants.AnimationsNames import ChestAnim, EnemyAnim, FloorAnim, PlayerAnim, WallAnim

_TILESET_CACHE: dict[str, pygame.Surface] = {}


def _get_tileset_surface(sheet_path: str) -> pygame.Surface:
    key = str(Path(sheet_path).resolve())
    if key not in _TILESET_CACHE:
        _TILESET_CACHE[key] = pygame.image.load(Path(sheet_path)).convert_alpha()
    return _TILESET_CACHE[key]


_PLAYER_ANIMATIONS_JSON = r"modules/Modulo 4/json/PlayerAnimations.json"
_PROPS_ANIMATIONS_JSON = r"modules/Modulo 4/json/PropsAnimation.json"
_ENEMY_ANIMATIONS_JSON = str(Path(__file__).resolve().parents[1] / "json" / "EnemyAnimations.json")


def _recenter_opaque_on_canvas(surface: pygame.Surface) -> pygame.Surface:
    """
    Reposiciona el dibujo no transparente para que su bounding box quede centrado
    en el canvas (mismo tamaño). Útil cuando el personaje no ocupa el centro del tile.
    """
    w, h = surface.get_size()
    bbox = surface.get_bounding_rect()
    if bbox.width == 0 or bbox.height == 0:
        return surface
    canvas = pygame.Surface((w, h), pygame.SRCALPHA)
    ox = (w - bbox.width) // 2 - bbox.x
    oy = (h - bbox.height) // 2 - bbox.y
    canvas.blit(surface, (ox, oy))
    return canvas


class BaseAnimation:
    def __init__(
        self,
        name,
        sheet_path,
        frames_per_strip,
        width,
        height,
        scale,
        loop=True,
        center_opaque_in_cell: bool = False,
    ):
        self.name = name
        self.frames_per_strip = frames_per_strip
        self.width = width
        self.height = height
        self.scale = scale
        self.loop = loop
        self._center_opaque_in_cell = center_opaque_in_cell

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
            scaled = pygame.transform.scale(
                frame, (self.width * self.scale, self.height * self.scale)
            )
            if self._center_opaque_in_cell:
                scaled = _recenter_opaque_on_canvas(scaled)
            frames.append(scaled)
        return frames

    def tick(self):
        if not self.animation_frames:
            return
        now = pygame.time.get_ticks()
        if now - self.last_update <= self.frame_duration_ms:
            return
        n = len(self.animation_frames)
        if self.loop:
            self.current_frame = (self.current_frame + 1) % n
            self.last_update = now
        elif self.current_frame < n - 1:
            self.current_frame += 1
            self.last_update = now
        # Último frame y sin loop: no actualizar `last_update` aquí, para que
        # `strip_played_through` pueda medir cuánto se muestra ese frame.

    def draw(self, window, x, y):
        if not self.animation_frames:
            return
        window.blit(self.animation_frames[self.current_frame], (x, y))


def strip_played_through(anim: BaseAnimation | None) -> bool:
    """
    True cuando un clip sin `loop` ha llegado al último frame y ha transcurrido
    al menos `frame_duration_ms` desde el último avance (un ciclo completo del último frame).
    """
    if anim is None or anim.loop or not anim.animation_frames:
        return False
    last_i = len(anim.animation_frames) - 1
    if anim.current_frame < last_i:
        return False
    return pygame.time.get_ticks() - anim.last_update > anim.frame_duration_ms


class PlayerAnimations:
    def __init__(self, width, height, scale):
        self._width = width
        self._height = height
        self._scale = scale
        self.animation_json_path = Path(_PLAYER_ANIMATIONS_JSON)
        self.animations = self._load_animations()
        self.starting_animation = PlayerAnim.IDLE

    def _load_animations(self):
        animations = []
        if not self.animation_json_path.is_file():
            print(f"No se encontró el JSON de animaciones: {self.animation_json_path}")
            return animations
        with open(self.animation_json_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        for entry in data:
            try:
                # Por defecto sin loop: ataque, golpe y muerte (el resto suele ser cíclico).
                default_loop = entry["name"] not in (
                    PlayerAnim.ATTACK,
                    PlayerAnim.HIT,
                    PlayerAnim.DEATH,
                )
                animations.append(
                    BaseAnimation(
                        entry["name"],
                        entry["sheet"],
                        entry["frames_per_strip"],
                        self._width,
                        self._height,
                        self._scale,
                        loop=entry.get("loop", default_loop),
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

    def reset_animation(self, name):
        anim = self.get_animation(name)
        if anim is not None:
            anim.current_frame = 0
            anim.last_update = pygame.time.get_ticks()
 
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
        cx = x + self._width // 2
        cy = y + self._height // 2
        dest = frame.get_rect(center=(cx, cy))
        window.blit(frame, dest)
        return True


class ChestAnimations:
    def __init__(self, width, height, scale):
        self._width = width
        self._height = height
        self._scale = scale
        self.animation_json_path = Path(_PROPS_ANIMATIONS_JSON)
        self.animations = self._load_animations()
        self.starting_animation = ChestAnim.CLOSED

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


class EnemyAnimations:
    """Animaciones de enemigos definidas en EnemyAnimations.json (lista de entradas)."""

    def __init__(self, width, height, scale):
        self._width = width
        self._height = height
        self._scale = scale
        self.animation_json_path = Path(_ENEMY_ANIMATIONS_JSON)
        self.animations = self._load_animations()
        self.starting_animation = EnemyAnim.IDLE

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
                        loop=entry.get("loop", True),
                        center_opaque_in_cell=True,
                    )
                )
            except (pygame.error, OSError, KeyError, ValueError, ZeroDivisionError) as err:
                print(f"Omitiendo animación de enemigo {entry.get('name', '?')}: {err}")
        return animations

    def get_animation(self, name):
        for animation in self.animations:
            if animation.name == name:
                return animation
        return None

    def reset_animation(self, name):
        anim = self.get_animation(name)
        if anim is not None:
            anim.current_frame = 0
            anim.last_update = pygame.time.get_ticks()

    def played_through(self, name: str) -> bool:
        return strip_played_through(self.get_animation(name))

    def display_pixel_size(self) -> tuple[int, int]:
        """Tamaño en píxeles de un frame escalado (celda lógica × scale)."""
        return (self._width * self._scale, self._height * self._scale)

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
        """Dibuja con (x,y) como esquina superior izquierda del slot escalado (ver Floor)."""
        anim = self._resolve_animation(requested_name)
        if anim is None:
            return False
        frame = anim.animation_frames[anim.current_frame]
        slot_w = self._width * self._scale
        slot_h = self._height * self._scale
        cx = x + slot_w // 2
        cy = y + slot_h // 2
        dest = frame.get_rect(center=(cx, cy))
        window.blit(frame, dest)
        return True

    def draw_centered(
        self,
        window,
        requested_name,
        center_x: float,
        center_y: float,
        _direction: int = 1,
    ) -> bool:
        """Un solo pivote: centro del frame en coordenadas de mundo (sin doble offset)."""
        anim = self._resolve_animation(requested_name)
        if anim is None:
            return False
        frame = anim.animation_frames[anim.current_frame]
        dest = frame.get_rect(center=(int(center_x), int(center_y)))
        window.blit(frame, dest)
        return True


class TilesetStaticAnimation:
    """Un solo frame recortado de un tileset en rejilla (celdas tile_size × tile_size)."""

    def __init__(self, name, sheet_path, tile_col, tile_row, tile_size, width, height, scale):
        self.name = name
        self.width = width
        self.height = height
        self.scale = scale

        sheet = _get_tileset_surface(sheet_path)
        x = tile_col * tile_size
        y = tile_row * tile_size
        rect = pygame.Rect(x, y, tile_size, tile_size)
        frame = sheet.subsurface(rect).copy()
        scaled = pygame.transform.scale(frame, (width * scale, height * scale))
        self.animation_frames = [scaled]

        self.current_frame = 0
        self.last_update = 0
        self.frame_duration_ms = 100

    def tick(self):
        pass


class WallsAnimations:
    def __init__(self, width, height, scale):
        self._width = width
        self._height = height
        self._scale = scale
        self.animation_json_path = Path(_PROPS_ANIMATIONS_JSON)
        self.animations = self._load_animations()
        self.starting_animation = (
            self.animations[0].name if self.animations else WallAnim.TOP_PLAIN
        )

    def _load_animations(self):
        animations = []
        if not self.animation_json_path.is_file():
            print(f"No se encontró el JSON de animaciones: {self.animation_json_path}")
            return animations
        with open(self.animation_json_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        for entry in data.get("walls_animations", []):
            try:
                if "tile_col" in entry and "tile_row" in entry:
                    animations.append(
                        TilesetStaticAnimation(
                            entry["name"],
                            entry["sheet"],
                            entry["tile_col"],
                            entry["tile_row"],
                            entry.get("tile_size", 16),
                            self._width,
                            self._height,
                            self._scale,
                        )
                    )
                else:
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
                print(f"Omitiendo animación de muro {entry.get('name', '?')}: {err}")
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
        # Centro del tile en pantalla = mitad del slot escalado (coincide con Wall.rect / collision).
        slot_w = self._width * self._scale
        slot_h = self._height * self._scale
        cx = x + slot_w // 2
        cy = y + slot_h // 2
        dest = frame.get_rect(center=(cx, cy))
        window.blit(frame, dest)
        return True


class FloorAnimations:
    def __init__(self, width, height, scale):
        self._width = width
        self._height = height
        self._scale = scale
        self.animation_json_path = Path(_PROPS_ANIMATIONS_JSON)
        self.animations = self._load_animations()
        self.starting_animation = (
            self.animations[0].name if self.animations else FloorAnim.PLAIN
        )

    def _load_animations(self):
        animations = []
        if not self.animation_json_path.is_file():
            print(f"No se encontró el JSON de animaciones: {self.animation_json_path}")
            return animations
        with open(self.animation_json_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        for entry in data.get("floor_animations", []):
            try:
                if "tile_col" in entry and "tile_row" in entry:
                    animations.append(
                        TilesetStaticAnimation(
                            entry["name"],
                            entry["sheet"],
                            entry["tile_col"],
                            entry["tile_row"],
                            entry.get("tile_size", 16),
                            self._width,
                            self._height,
                            self._scale,
                        )
                    )
                else:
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
                print(f"Omitiendo animación de piso {entry.get('name', '?')}: {err}")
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
        slot_w = self._width * self._scale
        slot_h = self._height * self._scale
        cx = x + slot_w // 2
        cy = y + slot_h // 2
        dest = frame.get_rect(center=(cx, cy))
        window.blit(frame, dest)
        return True