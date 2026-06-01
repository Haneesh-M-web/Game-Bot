import pygame
from game import GameManager, SCREEN_WIDTH, SCREEN_HEIGHT


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    manager = GameManager(screen)
    running = True

    while running:
        dt = clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                manager.handle_keydown(event)

        manager.update(dt)
        manager.draw()
        pygame.display.flip()

    pygame.quit()


if __name__ == '__main__':
    main()
