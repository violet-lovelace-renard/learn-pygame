import chess
import pygame

from constants import *

class SelectedPiece:
    def __init__(self, type: chess.PieceType, square: chess.Square) -> None:
        self.type = type
        self.square = square


class App:
    def __init__(self) -> None:
        pygame.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True

        self.board = chess.Board()
        self.selected: SelectedPiece | None = None

    def mainloop(self) -> None:
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.__render()

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

    def handle_events(self) -> None:
        pass

    def __coords_of_rank_file(self, rank: int, file: int) -> tuple[float, float]:
        return (SCREEN_WIDTH / 2 - 4 * SQUARE_SIZE + file * SQUARE_SIZE,
                SCREEN_HEIGHT / 2 + 3 * SQUARE_SIZE - rank * SQUARE_SIZE)

    def __coords_of_square(self, square: chess.Square) -> tuple[float, float]:
        return self.__coords_of_rank_file(chess.square_rank(square),
                                          chess.square_file(square))

    def __render(self) -> None:
        self.screen.fill(BACKGROUND_COLOR)

        [self.screen.blit(DARK_SQUARE, self.__coords_of_rank_file(rank, file))
            if (rank + file) % 2 == 0 else
         self.screen.blit(LIGHT_SQUARE, self.__coords_of_rank_file(rank, file))
            for rank in range(8) for file in range(8)]

        for square, piece in self.board.piece_map().items():
            self.screen.blit(PIECE_IMAGES[(piece.piece_type, piece.color)],
                             self.__coords_of_square(square))


def main() -> None:
    app = App()
    app.mainloop()


if __name__ == "__main__":
    main()
