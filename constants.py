import chess
import pygame

SCREEN_HEIGHT = 720
SCREEN_WIDTH = 1280

SQUARE_SIZE = 80

BACKGROUND_COLOR = pygame.Color("#301942")

LIGHT_SQUARE_COLOR = pygame.Color("#E198F6")
DARK_SQUARE_COLOR = pygame.Color("#9F10C2")

LIGHT_SQUARE = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
LIGHT_SQUARE.fill(LIGHT_SQUARE_COLOR)

DARK_SQUARE = pygame.Surface((SQUARE_SIZE, SQUARE_SIZE))
DARK_SQUARE.fill(DARK_SQUARE_COLOR)

PIECES = [chess.PAWN,
          chess.KNIGHT,
          chess.BISHOP,
          chess.ROOK,
          chess.QUEEN,
          chess.KING]

INITIAL_OF_PIECE = ["", "P", "N", "B", "R", "Q", "K"]

WHITE_PIECE_IMAGES = {(piece, chess.WHITE) :
                      pygame.image.load_sized_svg(f"assets/w{INITIAL_OF_PIECE[piece]}.svg",
                                                  (SQUARE_SIZE, SQUARE_SIZE))
                                                  for piece in PIECES}
BLACK_PIECE_IMAGES = {(piece, chess.BLACK) :
                      pygame.image.load_sized_svg(f"assets/b{INITIAL_OF_PIECE[piece]}.svg",
                                                  (SQUARE_SIZE, SQUARE_SIZE))
                                                  for piece in PIECES}
PIECE_IMAGES = {**WHITE_PIECE_IMAGES, **BLACK_PIECE_IMAGES}
