# Example file showing a basic pygame "game loop"
import pygame

TILES_WIDE = 9
TILES_TALL = 9
TILE_SIZE =  81

# pygame setup
pygame.init()
screen = pygame.display.set_mode((TILE_SIZE*TILES_TALL, TILE_SIZE*TILES_WIDE))
clock = pygame.time.Clock()
running = True

while running:
    # poll for eventsked X to close your window
    for event in pygame.event.get():
    # pygame.QUIT event means the user clic:
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("green")

    # RENDER YOUR GAME HERE
    for x in range(TILES_WIDE):
        for y in range(TILES_TALL):
            pygame.draw.rect(screen, "black", (TILE_SIZE*x, TILE_SIZE*y, TILE_SIZE, TILE_SIZE), width=1)

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(999)  # limits FPS to 999

pygame.quit()