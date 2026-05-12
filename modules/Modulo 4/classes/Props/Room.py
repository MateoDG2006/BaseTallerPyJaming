from classes.Props.Walls import CELL_PX, CornerWall, Floor, Wall
from constants.AnimationsNames import CornerAnim, FloorAnim, WallAnim


class DungeonRoom:
    """Sala rectangular: borde con `Wall`/`CornerWall` y relleno con celdas `Floor`."""

    _FLOOR_VARIANTS = (FloorAnim.PLAIN, FloorAnim.CRACKED, FloorAnim.DEBRIS)

    def __init__(self, origin_x, origin_y, interior_cols, interior_rows):
        self.origin_x = origin_x
        self.origin_y = origin_y
        self.interior_cols = interior_cols
        self.interior_rows = interior_rows
        self.floors: list[Floor] = []
        self.border: list[Wall | CornerWall] = []
        self._build(interior_cols, interior_rows)

    def _floor_variant(self, fx: int, fy: int) -> str:
        return self._FLOOR_VARIANTS[(fx + fy * 5) % len(self._FLOOR_VARIANTS)]

    def _build(self, iw: int, ih: int) -> None:
        tw, th = iw + 2, ih + 2
        for ty in range(th):
            for tx in range(tw):
                px = self.origin_x + tx * CELL_PX
                py = self.origin_y + ty * CELL_PX
                if tx == 0 and ty == 0:
                    self.border.append(CornerWall(px, py, CornerAnim.TOP_LEFT))
                elif tx == tw - 1 and ty == 0:
                    self.border.append(CornerWall(px, py, CornerAnim.TOP_RIGHT))
                elif tx == 0 and ty == th - 1:
                    self.border.append(CornerWall(px, py, CornerAnim.BOT_LEFT))
                elif tx == tw - 1 and ty == th - 1:
                    self.border.append(CornerWall(px, py, CornerAnim.BOT_RIGHT))
                elif ty == 0:
                    seg = WallAnim.TOP_PLAIN if tx % 2 else WallAnim.TOP_CRACKED
                    self.border.append(Wall(px, py, seg))
                elif ty == th - 1:
                    seg = WallAnim.BOTTOM_CRACKED if tx % 2 else WallAnim.BOTTOM_PLAIN
                    self.border.append(Wall(px, py, seg))
                elif tx == 0:
                    self.border.append(Wall(px, py, WallAnim.SIDE_L))
                elif tx == tw - 1:
                    self.border.append(Wall(px, py, WallAnim.SIDE_R))
                else:
                    fx, fy = tx - 1, ty - 1
                    self.floors.append(Floor(px, py, self._floor_variant(fx, fy)))

    def update(self) -> None:
        for tile in self.floors:
            tile.update()
        for piece in self.border:
            piece.update()

    def draw(self, surface) -> None:
        for tile in self.floors:
            tile.draw(surface)
        for piece in self.border:
            piece.draw(surface)
