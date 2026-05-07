# Propuesta de Taller: Desarrollo de Videojuegos con Python y Pygame

**Framework:** Pygame  
**Duración:** 2 horas  
**Modalidad:** Hands-On (el facilitador explica → los estudiantes programan)

---

## Objetivo General

Que cada estudiante construya un videojuego 2D funcional desde cero, dominando los conceptos fundamentales del desarrollo de juegos con Python mediante una experiencia completamente práctica e interactiva.

---

## Dinámica de Trabajo

- El facilitador proyecta su pantalla en todo momento
- Cada estudiante trabaja en su propia computadora
- Los conceptos se acumulan: cada módulo construye sobre el anterior
- Los errores son bienvenidos y se resuelven en vivo
- Al terminar, cada uno se lleva un juego propio y funcional

---

## Estructura del Taller

| # | Módulo | Tiempo |
|---|--------|--------|
| 0 | Setup e Instalación | 0 – 10 min |
| 1 | Entorno y Primera Ventana | 10 – 20 min |
| 2 | Elementos, Sprites y Animaciones | 20 – 35 min |
| 3 | Controles e Interacciones | 35 – 50 min |
| 4 | Colisiones y Gravedad | 50 – 65 min |
| 5 | Worldbuilding y Entidades | 65 – 80 min |
| 6 | Inteligencia Artificial Aliada y Enemiga | 80 – 95 min |
| 7 | Audio, Diálogos y Efectos de Sonido | 95 – 105 min |
| 8 | Sistemas Avanzados | 105 – 120 min |

---

## Módulo 0 · Setup e Instalación `0 – 10 min`

**¿Qué se instala?**
- Python 3.8 o superior (verificar que esté en PATH)
- Pygame mediante pip desde la terminal
- Editor de código recomendado: VS Code o PyCharm

**¿Qué se verifica?**
- Que pygame importa correctamente desde Python
- Que la versión es 2.x o superior
- Que todos tienen su carpeta de proyecto creada

> 🎯 **Actividad:** Instalar Pygame, verificar la instalación ejecutando una línea de Python y crear la carpeta del proyecto con el nombre que quieran para su juego.

---

## Módulo 1 · Entorno y Primera Ventana `10 – 20 min`

**¿Qué se programa?**
- La inicialización de Pygame
- La creación de una ventana con tamaño y título personalizados
- El game loop básico (bucle principal del juego)
- La captura del evento de cierre de ventana
- El control de FPS con el reloj de Pygame

**Conceptos clave**
- Los 3 pilares del game loop: **eventos → lógica → dibujo**
- Qué son los FPS y por qué el reloj es fundamental
- El sistema de coordenadas de Pygame (eje Y invertido)

**Resultado esperado:** Una ventana de color que se puede abrir y cerrar sin errores.

> 🎯 **Actividad:** Escribir el game loop desde cero, cambiar el color de fondo con valores RGB, modificar el tamaño y título de la ventana.  
> **Desafío:** lograr que la ventana cambie de color con el tiempo.

---

## Módulo 2 · Elementos, Sprites y Animaciones `20 – 35 min`

**¿Qué se programa?**
- Dibujo de formas geométricas básicas (rectángulos, círculos, líneas)
- Creación de la clase `Jugador` usando el sistema de Sprites de Pygame
- Carga de imágenes desde disco y uso como sprite
- Sistema de animación por frames: cambio de imagen según un timer
- Grupos de sprites para actualizar y dibujar en lote

**Conceptos clave**
- Por qué usar clases para los objetos del juego (encapsulamiento)
- Qué es un sprite y qué es un rect en Pygame
- La diferencia entre `Surface` e `Image`
- Cómo funciona la animación por frames en juegos 2D

**Resultado esperado:** Un personaje visible en pantalla con animación básica de 2-3 frames.

> 🎯 **Actividad:** Crear la clase Jugador, instanciarla con un grupo de sprites e implementar animación por frames.  
> **Desafío:** agregar 3 enemigos con diferente color en posiciones distintas.

---

## Módulo 3 · Controles e Interacciones `35 – 50 min`

**¿Qué se programa?**
- Lectura del estado del teclado para movimiento continuo (WASD / flechas)
- Captura de eventos de teclado para acciones puntuales (saltar, atacar, abrir menú)
- Lectura del mouse: posición y clicks
- Cálculo del ángulo entre el jugador y el cursor (para apuntar)

**Conceptos clave**
- Diferencia entre `get_pressed()` (continuo) y `KEYDOWN` (evento único)
- Cómo representar la velocidad con `vel_x` y `vel_y`
- Cómo evitar que el jugador salga de los bordes de la pantalla

**Resultado esperado:** El jugador se mueve fluidamente y, opcionalmente, mira hacia el mouse.

> 🎯 **Actividad:** Implementar movimiento en 4 direcciones, limitar al jugador a los bordes y agregar una acción con tecla.  
> **Desafío:** hacer que el sprite rote visualmente hacia la posición del mouse.

---

## Módulo 4 · Colisiones y Gravedad `50 – 65 min`

**¿Qué se programa?**
- Detección de colisión entre dos sprites individuales
- Detección de colisión entre un sprite y un grupo (jugador vs. enemigos)
- Sistema de gravedad: velocidad vertical que aumenta con el tiempo
- Colisión vertical con plataformas (aterrizar sobre una superficie)
- Mecánica de salto con condición de estar en el suelo

**Conceptos clave**
- Cómo funcionan los rectángulos de colisión (hitboxes)
- Por qué la gravedad es una aceleración, no una velocidad constante
- La lógica de colisión según la dirección del movimiento

**Resultado esperado:** El jugador cae, aterriza en plataformas y puede saltar. Al tocar un enemigo ocurre algo.

> 🎯 **Actividad:** Agregar gravedad, crear plataformas con colisión vertical e implementar el salto.  
> **Desafío:** diseñar un nivel de 4-5 plataformas a distintas alturas.

---

## Módulo 5 · Worldbuilding y Entidades `65 – 80 min`

**¿Qué se programa?**
- Sistema de cámara que sigue al jugador en un mundo más grande que la pantalla
- Representación de niveles mediante tilemaps (mapas en grillas de texto)
- Función para leer el mapa y crear automáticamente plataformas y enemigos
- Clase `Item` para objetos coleccionables (monedas, vidas, power-ups)
- Lógica de recolección al colisionar con un ítem

**Conceptos clave**
- Qué es un offset de cámara y cómo afecta al dibujo
- La diferencia entre coordenadas del mundo y coordenadas de pantalla
- Por qué los tilemaps son el estándar en juegos 2D clásicos

**Resultado esperado:** Un nivel generado desde un mapa de texto, con cámara funcional e ítems distribuidos.

> 🎯 **Actividad:** Implementar la cámara, diseñar un tilemap propio y crear la función de carga de mapa.  
> **Desafío:** agregar monedas coleccionables y mostrar el contador en pantalla.

---

## Módulo 6 · Inteligencia Artificial Aliada y Enemiga `80 – 95 min`

**¿Qué se programa?**
- Máquina de estados finita (FSM) para el comportamiento del enemigo
- Estado `patrullar`: movimiento automático entre dos puntos
- Estado `perseguir`: moverse hacia el jugador cuando está cerca
- Estado `atacar`: acción especial al estar en rango de ataque
- Estado `huir`: alejarse cuando la vida está baja
- Aliado con IA de seguimiento: acompaña al jugador manteniendo distancia

**Conceptos clave**
- Qué es una máquina de estados y por qué es ideal para IA de juegos
- Cómo calcular distancia entre dos puntos con el teorema de Pitágoras
- Cómo normalizar una dirección para moverse a velocidad constante

**Resultado esperado:** Enemigos que patrullan, persiguen y atacan de forma autónoma.

> 🎯 **Actividad:** Implementar la FSM del enemigo con al menos 3 estados y mostrar el estado activo en pantalla (debug).  
> **Desafío:** crear un aliado que detecte enemigos cercanos y los ataque.

---

## Módulo 7 · Audio, Diálogos y Efectos de Sonido `95 – 105 min`

**¿Qué se programa?**
- Inicialización del mezclador de audio de Pygame
- Carga y reproducción de música de fondo en bucle
- Carga y reproducción de efectos de sonido (SFX): salto, daño, moneda
- Control de volumen para música y SFX por separado
- Sistema de diálogos: caja de texto con nombre del personaje, mensaje y avance por tecla

**Conceptos clave**
- Diferencia entre música de fondo (streaming) y SFX (en memoria)
- Cuándo disparar un SFX (vinculado a eventos del juego, no al game loop)
- Cómo estructurar una conversación como lista de tuplas `(nombre, texto)`

**Resultado esperado:** El juego suena con música y SFX. Al interactuar con un NPC se abre una caja de diálogo navegable.

> 🎯 **Actividad:** Agregar música de fondo, vincular un SFX al salto e implementar la caja de diálogo.  
> **Desafío:** crear un diálogo de múltiples líneas que asigne una misión al jugador.

---

## Módulo 8 · Sistemas Avanzados `105 – 120 min`

### Inventario
- Sistema de slots con capacidad limitada
- Agregar y usar ítems desde el inventario
- HUD visual con slot seleccionado resaltado
- Cambio de slot con teclas 1-5 o rueda del mouse

### Sistema de Disparos
- Clase `Bala` con velocidad en función del ángulo hacia el mouse
- Instanciación al hacer click y agregado al grupo de proyectiles
- Eliminación automática al salir del rango o al colisionar
- Colisión balas vs. enemigos con lógica de daño

### Generación Procedural de Niveles
- Función que genera plataformas en posiciones aleatorias con reglas mínimas
- Control de densidad y separación mínima para que el nivel sea jugable
- Siembra aleatoria (seed) para generar niveles reproducibles

### Otras ideas a explorar
- Grillas: inventario tipo Minecraft o tableros de puzzle
- Sistema de guardar/cargar partida con JSON
- Pantalla de menú principal con botones interactivos
- Sistema de partículas para explosiones o efectos visuales

> 🎯 **Actividad:** Elegir al menos uno de los sistemas e implementarlo.  
> **Desafío final:** integrar todo — nivel procedural + disparos + inventario + enemigos con IA.

---

## Cierre y Próximos Pasos

**Al terminar el taller, cada estudiante tendrá:**
- Un videojuego 2D funcional y propio con mecánicas reales
- Comprensión del ciclo de desarrollo de un juego (game loop, estados, entidades)
- Base sólida para continuar aprendiendo de forma autónoma

**Recursos recomendados:**
- Documentación oficial: [pygame.org/docs](https://pygame.org/docs)
- Assets gratuitos: [itch.io/game-assets](https://itch.io/game-assets) (filtrar por Free)
- Generador de SFX gratuito: [jsfxr.com](https://sfxr.me)
- Editor de pixel art online: [piskelapp.com](https://piskelapp.com)
- Editor de tilemaps: [Tiled](https://mapeditor.org)
- Canal recomendado: **Clear Code** en YouTube

**Posibles continuaciones:**
- Parte 2: Introducción a Godot para exportar a web y móvil
- Parte 3: Integración de LLMs como NPCs con comportamiento dinámico
- Jam interna: competencia de 48hs para crear un juego completo con lo aprendido

---

> *El mejor videojuego es el que terminas.*