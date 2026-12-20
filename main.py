# Example file showing a basic pygame "game loop"
import pygame

from Settings import TILE_SIZE, TILES_TALL, TILES_WIDE
from Game import Game

# pygame setup
pygame.init()
screen = pygame.display.set_mode((TILE_SIZE*TILES_TALL, TILE_SIZE*TILES_WIDE))
clock = pygame.time.Clock()
running = True

game = Game()

while running:
    # poll for eventsked X to close your window
    for event in pygame.event.get():
        # pygame.QUIT event means the user clic:
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            tile_x = int(mouse_pos[0] / TILE_SIZE)
            tile_y = int(mouse_pos[1] / TILE_SIZE)
            game.click_tile(tile_x, tile_y)

    # fill the screen with a color to wipe away anything from last frame
    game.draw(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 

pygame.quit()