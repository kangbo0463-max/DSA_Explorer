import pygame
import sys

pygame.init()
pygame.font.init()

from data_structures import run_data_structures
from sorting_visualizer import run_sorting_visualizer
from graph_visualizer import run_graph_visualizer
from heap_visualizer import run_heap_visualizer
from pathfinding_puzzle import run_pathfinding_puzzle


WIDTH, HEIGHT = 1000, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("DSA Explorer and Visualiser App")

FONT = pygame.font.SysFont(None, 44)
SMALL_FONT = pygame.font.SysFont(None, 28)

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
BLUE = (80, 140, 220)
LIGHT_BLUE = (175, 210, 250)
GRAY = (235, 235, 235)


def draw_text(text, x, y, font=FONT, color=BLACK):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def draw_button(text, rect):
    pygame.draw.rect(screen, LIGHT_BLUE, rect, border_radius=12)
    pygame.draw.rect(screen, BLUE, rect, 3, border_radius=12)
    text_image = SMALL_FONT.render(text, True, BLACK)
    text_rect = text_image.get_rect(center=rect.center)
    screen.blit(text_image, text_rect)


def main_menu():
    clock = pygame.time.Clock()

    buttons = {
        "Data Structures": pygame.Rect(360, 170, 280, 55),
        "Sorting Algorithms": pygame.Rect(360, 240, 280, 55),
        "Graph Traversal": pygame.Rect(360, 310, 280, 55),
        "Heap Visualizer": pygame.Rect(360, 380, 280, 55),
        "Pathfinding Puzzle": pygame.Rect(360, 450, 280, 55),
        "Quit": pygame.Rect(360, 520, 280, 55)
    }

    while True:
        screen.fill(GRAY)

        draw_text("DSA Explorer and Visualiser App", 230, 60)
        draw_text("Python + Pygame Interactive Learning Tool", 310, 115, SMALL_FONT)

        for text, rect in buttons.items():
            draw_button(text, rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                if buttons["Data Structures"].collidepoint(pos):
                    run_data_structures(screen)
                elif buttons["Sorting Algorithms"].collidepoint(pos):
                    run_sorting_visualizer(screen)
                elif buttons["Graph Traversal"].collidepoint(pos):
                    run_graph_visualizer(screen)
                elif buttons["Heap Visualizer"].collidepoint(pos):
                    run_heap_visualizer(screen)
                elif buttons["Pathfinding Puzzle"].collidepoint(pos):
                    run_pathfinding_puzzle(screen)
                elif buttons["Quit"].collidepoint(pos):
                    pygame.quit()
                    sys.exit()

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main_menu()