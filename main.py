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
            self.__handle_events()
            self.__render()

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

    def __handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                self.__handle_click(event)

    def __handle_click(self, event: pygame.Event) -> None:
        square = self.__square_of_coords(*event.pos)

        if not self.selected:
            if not square:
                return
            piece = self.board.piece_at(square)
            if not piece:
                return
            if piece.color != self.board.turn:
                return

            self.selected = SelectedPiece(piece.piece_type, square)

        else:
            if not square or square == self.selected.square:
                self.selected = None
                return

            piece = self.board.piece_at(square)

            if piece and piece.color == self.board.turn:
                self.selected = SelectedPiece(piece.piece_type, square)
                return

            move = chess.Move(self.selected.square, square)
            # TODO: promotion
            if self.board.is_legal(move):
                self.board.push(move)
            else:
                self.selected = None

    def __coords_of_rank_file(self, rank: int, file: int) -> tuple[float, float]:
        return (SCREEN_WIDTH / 2 - 4 * SQUARE_SIZE + file * SQUARE_SIZE,
                SCREEN_HEIGHT / 2 + 3 * SQUARE_SIZE - rank * SQUARE_SIZE)

    def __coords_of_square(self, square: chess.Square) -> tuple[float, float]:
        return self.__coords_of_rank_file(chess.square_rank(square),
                                          chess.square_file(square))

    def __rank_file_of_coords(self, x: float, y: float) -> tuple[int, int] | None:
        if (x < SCREEN_WIDTH / 2 - 4 * SQUARE_SIZE or
            x >= SCREEN_WIDTH / 2 + 4 * SQUARE_SIZE or
            y < SCREEN_HEIGHT / 2 - 4 * SQUARE_SIZE or
            y >= SCREEN_HEIGHT / 2 + 4 * SQUARE_SIZE):
            return None

        return (int((-y + (SCREEN_HEIGHT / 2 + 4 * SQUARE_SIZE)) / SQUARE_SIZE),
                int((x - (SCREEN_WIDTH / 2 - 4 * SQUARE_SIZE)) / SQUARE_SIZE))

    def __square_of_coords(self, x: float, y: float) -> chess.Square | None:
        rf = self.__rank_file_of_coords(x, y)
        return rf and chess.square(rf[1], rf[0])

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
