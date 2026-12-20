import pygame
import random
# import tile file while pyle isle

from Settings import TILE_SIZE

TILE_IMAGE = pygame.image.load("bombb.png")

class Tile:
    def __init__(self, x, y):
        self.dangerous = random.randint(1,5) == 1
        self.clicked = False
        self.x = x
        self.y = y

    def draw(self, screen):
        color = "black"

        if self.clicked == True:
            if self.dangerous == True:
                screen.blit(TILE_IMAGE, (TILE_SIZE*self.x, TILE_SIZE*self.y))
        else:
            pygame.draw.rect(screen, color, (TILE_SIZE*self.x, TILE_SIZE*self.y, TILE_SIZE, TILE_SIZE))

    def click(self):
        self.clicked = True