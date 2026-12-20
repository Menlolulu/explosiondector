#I like game :)

from Settings import TILES_TALL, TILES_WIDE 
from Tile import Tile

class Game:
    def __init__(self):
        self.tiles = []
        for x in range(TILES_WIDE):
            tile_row = []
            for y in range(TILES_TALL):
                tile_row.append(Tile(x, y))
            self.tiles.append(tile_row)

    def draw(self, screen):
        screen.fill("green")

        # RENDER YOUR GAME HERE
        for row in self.tiles:
            for tile in row:
                tile.draw(screen)

    def click_tile(self, x, y):
        self.tiles[x][y].click()