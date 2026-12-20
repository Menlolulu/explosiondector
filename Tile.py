import pygame
# import tile file while pyle isle

from Settings import TILE_SIZE

class Tile:
    def __init__(self, x, y):
        self.dangerous = False
        self.clicked = False
        self.x = x
        self.y = y

    def draw(self, screen):
        color = "black"

        if self.clicked == True:
            color="red"

        pygame.draw.rect(screen, color, (TILE_SIZE*self.x, TILE_SIZE*self.y, TILE_SIZE, TILE_SIZE))

    def click(self):
        self.clicked = True