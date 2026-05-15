import pygame
import random

pygame.font.init()

FONT = pygame.font.SysFont(None, 34)
SMALL_FONT = pygame.font.SysFont(None, 24)

BLACK = (20, 20, 20)
GRAY = (235, 235, 235)
BLUE = (90, 150, 240)
RED = (240, 100, 100)
GREEN = (120, 220, 140)
YELLOW = (250, 220, 120)


def draw_text(screen, text, x, y, font=FONT, color=BLACK):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def draw_button(screen, text, rect):
    pygame.draw.rect(screen, YELLOW, rect, border_radius=8)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=8)
    image = SMALL_FONT.render(text, True, BLACK)
    screen.blit(image, image.get_rect(center=rect.center))


def draw_bars(screen, array, highlight=None):
    if highlight is None:
        highlight = []

    start_x = 120
    base_y = 470
    width = 45
    gap = 15

    for i, value in enumerate(array):
        height = value * 4
        x = start_x + i * (width + gap)
        y = base_y - height

        color = RED if i in highlight else BLUE

        pygame.draw.rect(screen, color, (x, y, width, height))
        pygame.draw.rect(screen, BLACK, (x, y, width, height), 2)
        draw_text(screen, str(value), x + 8, base_y + 8, SMALL_FONT)


def run_sorting_visualizer(screen):
    clock = pygame.time.Clock()

    array = [random.randint(20, 90) for _ in range(10)]

    mode = "None"
    sorting = False
    message = "Choose Bubble Sort, Selection Sort or Merge Sort."

    i = 0
    j = 0
    selection_min = 0

    buttons = {
        "Bubble Sort": pygame.Rect(90, 560, 130, 40),
        "Selection Sort": pygame.Rect(240, 560, 150, 40),
        "Merge Sort": pygame.Rect(410, 560, 130, 40),
        "Reset": pygame.Rect(560, 560, 100, 40),
        "Back": pygame.Rect(875, 30, 90, 40)
    }

    running = True
    while running:
        screen.fill(GRAY)

        draw_text(screen, "Phase 2: Sorting Algorithm Visualizer", 260, 30)
        draw_text(screen, message, 250, 75, SMALL_FONT)
        draw_text(screen, f"Current Algorithm: {mode}", 360, 110, SMALL_FONT)

        highlight = []

        if sorting:
            if mode == "Bubble Sort":
                if i < len(array) - 1:
                    if j < len(array) - i - 1:
                        highlight = [j, j + 1]
                        if array[j] > array[j + 1]:
                            array[j], array[j + 1] = array[j + 1], array[j]
                        j += 1
                    else:
                        j = 0
                        i += 1
                else:
                    sorting = False
                    message = "Bubble Sort completed."

            elif mode == "Selection Sort":
                if i < len(array) - 1:
                    if j < len(array):
                        highlight = [i, j, selection_min]
                        if array[j] < array[selection_min]:
                            selection_min = j
                        j += 1
                    else:
                        array[i], array[selection_min] = array[selection_min], array[i]
                        i += 1
                        j = i + 1
                        selection_min = i
                else:
                    sorting = False
                    message = "Selection Sort completed."

        draw_bars(screen, array, highlight)

        for text, rect in buttons.items():
            draw_button(screen, text, rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                if buttons["Bubble Sort"].collidepoint(pos):
                    mode = "Bubble Sort"
                    sorting = True
                    i = 0
                    j = 0
                    message = "Bubble Sort is running."

                elif buttons["Selection Sort"].collidepoint(pos):
                    mode = "Selection Sort"
                    sorting = True
                    i = 0
                    j = 1
                    selection_min = 0
                    message = "Selection Sort is running."

                elif buttons["Merge Sort"].collidepoint(pos):
                    mode = "Merge Sort"
                    array = merge_sort_for_visual(array)
                    sorting = False
                    message = "Merge Sort completed instantly for comparison."

                elif buttons["Reset"].collidepoint(pos):
                    array = [random.randint(20, 90) for _ in range(10)]
                    sorting = False
                    mode = "None"
                    message = "Array reset."

                elif buttons["Back"].collidepoint(pos):
                    running = False

        pygame.display.flip()
        clock.tick(6)


def merge_sort_for_visual(array):
    if len(array) <= 1:
        return array

    mid = len(array) // 2
    left = merge_sort_for_visual(array[:mid])
    right = merge_sort_for_visual(array[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result