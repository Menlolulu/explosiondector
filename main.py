# Example file showing a basic pygame "game loop"
import pygame

from Settings import TILE_SIZE, TILES_TALL, TILES_WIDE
from Tile import Tile

# pygame setup
pygame.init()
screen = pygame.display.set_mode((TILE_SIZE*TILES_TALL, TILE_SIZE*TILES_WIDE))
clock = pygame.time.Clock()
running = True

tiles = []
for x in range(TILES_WIDE):
    tile_row = []
    for y in range(TILES_TALL):
        tile_row.append(Tile(x, y))
    tiles.append(tile_row)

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
            tiles[tile_x][tile_y].click()

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("green")

    # RENDER YOUR GAME HERE
    for row in tiles:
        for tile in row:
            tile.draw(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(999)  # limits FPS to 999

pygame.quit()