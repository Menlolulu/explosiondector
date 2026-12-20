import pygame
# import tile file while pyle isle

from Settings import TILE_SIZE

class Tile:
    def __init__(self, x, y):
        self.dangerous = False
        self.x = x
        self.y = y

    def draw(self, screen):
        pygame.draw.rect(screen, "black", (TILE_SIZE*self.x, TILE_SIZE*self.y, TILE_SIZE, TILE_SIZE), width=1)