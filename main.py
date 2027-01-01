import pygame

from constants import *

class App:
    def __init__(self) -> None:
        pygame.init()

        self.screen = pygame.display.set_mode((1280, 720))
        self.clock = pygame.time.Clock()
        self.running = True

    def mainloop(self) -> None:
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.render()

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

    def render(self) -> None:
        self.screen.fill(BACKGROUND)


def main() -> None:
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
