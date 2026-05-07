
```text
░█████████                 ░█████                            ░██                      
░██     ░██                  ░██                                                      
░██     ░██ ░██    ░██       ░██   ░██████   ░█████████████  ░██░████████   ░████████ 
░█████████  ░██    ░██       ░██        ░██  ░██   ░██   ░██ ░██░██    ░██ ░██    ░██ 
░██         ░██    ░██ ░██   ░██   ░███████  ░██   ░██   ░██ ░██░██    ░██ ░██    ░██ 
░██         ░██   ░███ ░██   ░██  ░██   ░██  ░██   ░██   ░██ ░██░██    ░██ ░██   ░███ 
░██          ░█████░██  ░██████    ░█████░██ ░██   ░██   ░██ ░██░██    ░██  ░█████░██ 
                   ░██                                                            ░██ 
             ░███████                                                       ░███████  
                                                                                      
```
             Taller de Desarrollo de Videojuegos con Python + Pygame

Proyecto base del taller **PyJaming**: una experiencia hands-on para construir un videojuego 2D desde cero usando **Python** y **Pygame**.

## Objetivo

Construir un juego funcional mientras se aprenden los fundamentos del desarrollo de videojuegos:

- Game loop (`eventos -> logica -> dibujo`)
- Manejo de sprites y animaciones
- Movimiento e interacciones
- Colisiones, gravedad y entidades
- Sistemas avanzados (inventario, disparos, IA, audio)

## Estructura del Taller (2 horas)

| # | Modulo | Tiempo |
|---|--------|--------|
| 0 | Setup e Instalacion | 0-10 min |
| 1 | Entorno y Primera Ventana | 10-20 min |
| 2 | Elementos, Sprites y Animaciones | 20-35 min |
| 3 | Controles e Interacciones | 35-50 min |
| 4 | Colisiones y Gravedad | 50-65 min |
| 5 | Worldbuilding y Entidades | 65-80 min |
| 6 | IA Aliada y Enemiga | 80-95 min |
| 7 | Audio, Dialogos y SFX | 95-105 min |
| 8 | Sistemas Avanzados | 105-120 min |

## Estructura del Repositorio

```text
BaseTallerPyJaming/
├─ modules/
│  ├─ Modulo 1/
│  └─ Modulo 2/
│     ├─ classes/
│     │  ├─ Window.py
│     │  ├─ Player.py
│     │  └─ Animations.py
│     ├─ json/
│     │  └─ PlayerAnimations.json
│     ├─ main.py
│     └─ Explicacion.ipynb
├─ resources/
└─ Propuesta Taller PyJaming.md
```

## Requisitos

- Python **3.8+**
- Pygame **2.x**

## Instalacion y ejecucion

```bash
# 1) Crear entorno virtual (opcional pero recomendado)
python -m venv .venv

# 2) Activar entorno virtual
# Windows (PowerShell):
.venv\Scripts\Activate.ps1

# 3) Instalar dependencias
pip install pygame

# 4) Ejecutar modulo 2
python "modules/Modulo 2/main.py"
```

## Que se trabaja en Modulo 2

- Carga de assets desde disco
- Animacion por frames usando sprite sheets
- Seleccion de animacion (`idle`, `walk`, etc.)
- Inversion horizontal del sprite segun direccion
- Integracion de `Player` dentro de `Window` con loop a 60 FPS

## Recursos recomendados

- Documentacion oficial: [pygame.org/docs](https://pygame.org/docs)
- Assets gratuitos: [itch.io/game-assets](https://itch.io/game-assets)
- Editor de tilemaps: [Tiled](https://mapeditor.org)
- Pixel art online: [Piskel](https://www.piskelapp.com)
- SFX generator: [sfxr.me](https://sfxr.me)

## Roadmap sugerido

1. Completar gameplay base (movimiento, colisiones, objetivos)
2. Agregar enemigos con FSM (patrullar/perseguir/atacar)
3. Incorporar audio y UI (HUD, dialogos, feedback)
4. Extender con sistemas avanzados (inventario/disparos/procedural)

## Creditos

Material basado en la propuesta pedagógica del archivo `Propuesta Taller PyJaming.md`.

---

> El mejor videojuego es el que terminas.
