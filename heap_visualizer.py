import pygame
import heapq
import random

pygame.font.init()

FONT = pygame.font.SysFont(None, 34)
SMALL_FONT = pygame.font.SysFont(None, 24)

BLACK = (20, 20, 20)
GRAY = (235, 235, 235)
BLUE = (90, 150, 240)
GREEN = (120, 220, 140)
YELLOW = (250, 220, 120)
RED = (240, 100, 100)


def draw_text(screen, text, x, y, font=FONT, color=BLACK):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def draw_button(screen, text, rect):
    pygame.draw.rect(screen, YELLOW, rect, border_radius=8)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=8)
    image = SMALL_FONT.render(text, True, BLACK)
    screen.blit(image, image.get_rect(center=rect.center))


def draw_heap(screen, heap):
    positions = [
        (500, 140),
        (360, 260), (640, 260),
        (280, 400), (440, 400), (560, 400), (720, 400)
    ]

    for i in range(len(heap)):
        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(heap):
            pygame.draw.line(screen, BLACK, positions[i], positions[left], 3)

        if right < len(heap):
            pygame.draw.line(screen, BLACK, positions[i], positions[right], 3)

    for i, value in enumerate(heap):
        x, y = positions[i]
        pygame.draw.circle(screen, BLUE, (x, y), 32)
        pygame.draw.circle(screen, BLACK, (x, y), 32, 3)

        image = FONT.render(str(value), True, BLACK)
        screen.blit(image, image.get_rect(center=(x, y)))


def run_heap_visualizer(screen):
    clock = pygame.time.Clock()

    heap = []
    message = "Insert values into the min heap or extract the minimum value."

    buttons = {
        "Insert": pygame.Rect(300, 560, 120, 40),
        "Extract Min": pygame.Rect(450, 560, 150, 40),
        "Reset": pygame.Rect(630, 560, 100, 40),
        "Back": pygame.Rect(875, 30, 90, 40)
    }

    running = True
    while running:
        screen.fill(GRAY)

        draw_text(screen, "Phase 2: Heap Visualizer", 340, 30)
        draw_text(screen, message, 240, 75, SMALL_FONT)
        draw_text(screen, "Min Heap: parent node is smaller than child nodes.", 270, 110, SMALL_FONT)

        draw_heap(screen, heap)

        for text, rect in buttons.items():
            draw_button(screen, text, rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                if buttons["Insert"].collidepoint(pos):
                    if len(heap) < 7:
                        value = random.randint(1, 99)
                        heapq.heappush(heap, value)
                        message = f"Inserted {value} into heap."
                    else:
                        message = "Heap display is full. Click Reset."

                elif buttons["Extract Min"].collidepoint(pos):
                    if heap:
                        value = heapq.heappop(heap)
                        message = f"Extracted minimum value: {value}."
                    else:
                        message = "Heap is empty."

                elif buttons["Reset"].collidepoint(pos):
                    heap.clear()
                    message = "Heap reset."

                elif buttons["Back"].collidepoint(pos):
                    running = False

        pygame.display.flip()
        clock.tick(60)