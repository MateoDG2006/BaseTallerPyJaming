# pylint: disable=no-member
import pygame

from classes.Animations import PlayerAnimations, strip_played_through
from classes.Collisions import resolve_move_hitbox
from classes.Controls import InputSnapshot, MouseController
from classes.Interactions import PlayerInteraction
from constants.AnimationsNames import PlayerAnim
from constants.InteractionTypes import InteractionTypes


class Player:
    def __init__(self, x, y, width, height):
        self.passable = True
        self.x = x
        self.y = y

        self.width = width
        self.height = height

        self.player_animations = PlayerAnimations(width, height, 5)
        self.current_animation = PlayerAnim.IDLE

        self.direction = 1  # 1 = derecha, -1 = izquierda
        self.mouse_controller = MouseController()
        self.player_interaction = PlayerInteraction()
        self.interactables = []
        self.attack_targets = []
        self.contact_hazards = []

        self._taking_hit = False
        self._last_contact_damage_at_ms = 0
        self.contact_damage_interval_ms = 500

        self.walking_speed = 1
        self.running_speed = 3
        self.stamina_drain_run = 1
        self.stamina_regen_idle = 0
        self.damage = 15
        self.max_health = 100
        self.health = self.max_health
        self.max_durability = 100
        self.durability = self.max_durability
        self.max_stamina = 100
        self.stamina = self.max_stamina
        self.is_dead = False
        self.is_running = False

        self._attack_active = False
        self._attack_damage_applied = False
        self._attack_cooldown_until_ms = 0
        self.attack_cooldown_ms = 350
        self.attack_hit_frame_index = 3
        self.attack_hitbox_width = 55
        self.attack_hitbox_height_frac = 0.65
        self.attack_forward_offset = 8

    def set_interactables(self, interactables):
        self.interactables = interactables or []

    def set_attack_targets(self, targets):
        self.attack_targets = targets or []

    def set_contact_hazards(self, hazards):
        """Enemigos u objetos con `contact_damage` > 0 y `rect` que dañan al solaparse."""
        self.contact_hazards = hazards or []

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def update(
        self,
        interactions: InputSnapshot | None = None,
        solid_rects: list[pygame.Rect] | None = None,
    ):
        if self.is_dead:
            self.current_animation = PlayerAnim.DEATH
            self.player_animations.update(self.current_animation)
            return

        if self._taking_hit:
            self.player_animations.update(self.current_animation)
            self._tick_hit_reaction()
            self._update_interactions(interactions)
            return

        self._update_attack_phase(interactions)
        if not self._attack_active:
            self._move(interactions, solid_rects)
        self._update_contact_hazards()
        self._update_interactions(interactions)
        self.player_animations.update(self.current_animation)

    def draw(self, window):
        was_drawn = self.player_animations.draw(
            window,
            self.current_animation,
            self.x,
            self.y,
            self.direction,
        )
        if not was_drawn:
            pygame.draw.rect(
                window, (200, 60, 60), (self.x, self.y, self.width, self.height)
            )

    def run(self, run_held: bool, moving: bool) -> int:
        """
        Aplica carrera (consumo de stamina, velocidad alta) o marcha normal.
        Devuelve la velocidad a usar este frame.
        """
        self.is_running = bool(run_held and moving and self.stamina > 0)

        if self.is_running:
            self.stamina = max(0, self.stamina - self.stamina_drain_run)
            return self.running_speed

        self.rest(moving)
        return self.walking_speed

    def rest(self, moving: bool = False) -> bool:
        """
        Recupera stamina cuando no te mueves y `stamina_regen_idle` > 0.
        Si `moving` es True (corriendo/caminando), no regenera.
        """
        if (
            self.stamina_regen_idle <= 0
            or self.stamina >= self.max_stamina
            or moving
        ):
            return False
        self.stamina = min(
            self.max_stamina,
            self.stamina + self.stamina_regen_idle,
        )
        return True

    def _attack_hit_rect(self) -> pygame.Rect:
        w = self.attack_hitbox_width
        h = int(self.height * self.attack_hitbox_height_frac)
        top = self.y + (self.height - h) // 2
        fwd = self.attack_forward_offset
        if self.direction >= 0:
            return pygame.Rect(self.x + self.width + fwd, top, w, h)
        return pygame.Rect(self.x - fwd - w, top, w, h)

    def _apply_attack_hit(self):
        hit = self._attack_hit_rect()
        for target in self.attack_targets:
            if target is None or not hasattr(target, "take_damage"):
                continue
            tr = getattr(target, "rect", None)
            if tr is None and all(
                hasattr(target, a) for a in ("x", "y", "width", "height")
            ):
                tr = pygame.Rect(target.x, target.y, target.width, target.height)
            if tr is not None and hit.colliderect(tr):
                target.take_damage(self.damage)

    def _try_start_attack(self, interactions: InputSnapshot | None) -> None:
        now = pygame.time.get_ticks()
        if now < self._attack_cooldown_until_ms:
            return
        if not self.player_interaction.consume_attack_pressed(interactions):
            return
        self._attack_active = True
        self._attack_damage_applied = False
        self.current_animation = PlayerAnim.ATTACK
        self.player_animations.reset_animation(PlayerAnim.ATTACK)

    def _tick_active_attack(self) -> None:
        anim = self.player_animations.get_animation(PlayerAnim.ATTACK)
        if anim is None:
            self._end_attack()
            return

        if (
            not self._attack_damage_applied
            and anim.current_frame >= self.attack_hit_frame_index
        ):
            self._apply_attack_hit()
            self._attack_damage_applied = True

        last_i = len(anim.animation_frames) - 1
        if anim.current_frame >= last_i:
            now = pygame.time.get_ticks()
            if now - anim.last_update > anim.frame_duration_ms:
                self._end_attack()

    def _end_attack(self) -> None:
        self._attack_active = False
        self._attack_cooldown_until_ms = (
            pygame.time.get_ticks() + self.attack_cooldown_ms
        )
        attack_anim = self.player_animations.get_animation(PlayerAnim.ATTACK)
        if attack_anim is not None:
            attack_anim.current_frame = 0
        if not self.is_dead:
            self.current_animation = PlayerAnim.IDLE

    def _update_attack_phase(self, interactions: InputSnapshot | None) -> None:
        if self._attack_active:
            self._tick_active_attack()
        else:
            self._try_start_attack(interactions)

    def _move(
        self,
        interactions: InputSnapshot | None = None,
        solid_rects: list[pygame.Rect] | None = None,
    ):
        horizontal, vertical, run_held = self.player_interaction.read_movement_input(
            interactions
        )
        moving = horizontal != 0 or vertical != 0
        speed = self.run(run_held, moving)

        dx = horizontal * speed
        dy = vertical * speed

        if horizontal < 0:
            self.direction = -1
        elif horizontal > 0:
            self.direction = 1

        obstacles = solid_rects or []
        hitbox = self.rect.copy()
        resolve_move_hitbox(hitbox, dx, dy, obstacles)
        self.x, self.y = hitbox.x, hitbox.y

        if dx != 0 or dy != 0:
            self.current_animation = PlayerAnim.WALK
        else:
            self.current_animation = PlayerAnim.IDLE

    def _tick_hit_reaction(self) -> None:
        anim = self.player_animations.get_animation(PlayerAnim.HIT)
        if anim is None or strip_played_through(anim):
            self._taking_hit = False
            if not self.is_dead:
                self.current_animation = PlayerAnim.IDLE
            if anim is not None:
                self.player_animations.reset_animation(PlayerAnim.HIT)

    def _begin_hit_stun(self) -> None:
        if self._attack_active:
            self._end_attack()
        self._taking_hit = True
        self.current_animation = PlayerAnim.HIT
        self.player_animations.reset_animation(PlayerAnim.HIT)

    def _hazard_rect(self, hazard) -> pygame.Rect | None:
        r = getattr(hazard, "rect", None)
        if r is not None:
            return r
        if all(hasattr(hazard, a) for a in ("x", "y", "width", "height")):
            return pygame.Rect(hazard.x, hazard.y, hazard.width, hazard.height)
        return None

    def _update_contact_hazards(self) -> None:
        if not self.contact_hazards or self._taking_hit:
            return
        now = pygame.time.get_ticks()
        if now - self._last_contact_damage_at_ms < self.contact_damage_interval_ms:
            return
        for hazard in self.contact_hazards:
            if hazard is None or getattr(hazard, "is_dead", False):
                continue
            dmg = int(getattr(hazard, "contact_damage", 0) or 0)
            if dmg <= 0:
                continue
            other = self._hazard_rect(hazard)
            if other is None or not self.rect.colliderect(other):
                continue
            self.take_damage(dmg)
            self._last_contact_damage_at_ms = now
            return

    def interact(self, target, interactions: InputSnapshot | None = None):
        if target is None or not hasattr(target, "interaction"):
            return False

        if interactions is None:
            keys = pygame.key.get_pressed()
            interact_pressed = keys[pygame.K_e]
            mouse_pos = pygame.mouse.get_pos()
        else:
            interact_pressed = interactions.interact_pressed
            mouse_pos = interactions.mouse_pos

        if interact_pressed and self.mouse_controller.is_cursor_over_target(
            target, mouse_pos
        ):
            target.interaction.interact(InteractionTypes.INTERACT)

        return target.interaction.is_interacting

    def _update_interactions(self, interactions: InputSnapshot | None):
        if not self.interactables:
            return
        for target in self.interactables:
            self.interact(target, interactions)

    def take_damage(self, damage, *, apply_hit_stun: bool = True):
        if damage <= 0:
            return
        remaining = damage
        if self.durability > 0:
            absorbed = min(self.durability, remaining)
            self.durability -= absorbed
            remaining -= absorbed
        if remaining > 0:
            self.health -= remaining
        if self.health <= 0:
            self.health = 0
            self.is_dead = True
            self._taking_hit = False
            self._attack_active = False
            self.current_animation = PlayerAnim.DEATH
            self.player_animations.reset_animation(PlayerAnim.DEATH)
            return
        if apply_hit_stun:
            self._begin_hit_stun()

    def take_healing(self, healing):
        self.health += healing
        if self.health > self.max_health:
            self.health = self.max_health
