import pygame

pygame.font.init()

FONT = pygame.font.SysFont(None, 34)
SMALL_FONT = pygame.font.SysFont(None, 24)

BLACK = (20, 20, 20)
GRAY = (235, 235, 235)
BLUE = (100, 150, 240)
GREEN = (120, 220, 140)
YELLOW = (250, 220, 120)
RED = (240, 120, 120)
PURPLE = (180, 140, 240)


def draw_text(screen, text, x, y, font=FONT, color=BLACK):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def draw_button(screen, text, rect):
    pygame.draw.rect(screen, YELLOW, rect, border_radius=8)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=8)
    image = SMALL_FONT.render(text, True, BLACK)
    screen.blit(image, image.get_rect(center=rect.center))


def draw_stack(screen, stack):
    draw_text(screen, "Stack - LIFO", 80, 120)
    x = 100
    y = 430

    pygame.draw.rect(screen, BLACK, (80, 240, 140, 210), 3)

    for i, value in enumerate(stack):
        rect = pygame.Rect(x, y - i * 38, 100, 35)
        pygame.draw.rect(screen, BLUE, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)
        draw_text(screen, str(value), rect.x + 38, rect.y + 7, SMALL_FONT)


def draw_queue(screen, queue):
    draw_text(screen, "Queue - FIFO", 330, 120)

    x = 280
    y = 320

    for i, value in enumerate(queue):
        rect = pygame.Rect(x + i * 65, y, 55, 45)
        pygame.draw.rect(screen, GREEN, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)
        draw_text(screen, str(value), rect.x + 18, rect.y + 12, SMALL_FONT)

    draw_text(screen, "Front", 280, 380, SMALL_FONT)
    draw_text(screen, "Rear", 560, 380, SMALL_FONT)


def draw_linked_list(screen, linked_list):
    draw_text(screen, "Linked List", 690, 120)

    x = 610
    y = 220

    for i, value in enumerate(linked_list):
        rect = pygame.Rect(x + i * 75, y, 50, 40)
        pygame.draw.rect(screen, PURPLE, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)
        draw_text(screen, str(value), rect.x + 15, rect.y + 10, SMALL_FONT)

        if i < len(linked_list) - 1:
            pygame.draw.line(screen, BLACK, (rect.right, y + 20), (rect.right + 25, y + 20), 2)
            pygame.draw.polygon(screen, BLACK, [
                (rect.right + 25, y + 20),
                (rect.right + 15, y + 15),
                (rect.right + 15, y + 25)
            ])


def draw_bst(screen, bst_values):
    draw_text(screen, "BST Insert Demo", 690, 320)

    if not bst_values:
        return

    root = bst_values[0]
    draw_node(screen, root, 750, 380)

    left_x = 680
    right_x = 820
    y = 460

    for value in bst_values[1:]:
        if value < root:
            pygame.draw.line(screen, BLACK, (750, 400), (left_x, y), 2)
            draw_node(screen, value, left_x, y)
            left_x -= 50
        else:
            pygame.draw.line(screen, BLACK, (750, 400), (right_x, y), 2)
            draw_node(screen, value, right_x, y)
            right_x += 50


def draw_node(screen, value, x, y):
    pygame.draw.circle(screen, RED, (x, y), 25)
    pygame.draw.circle(screen, BLACK, (x, y), 25, 2)
    image = SMALL_FONT.render(str(value), True, BLACK)
    screen.blit(image, image.get_rect(center=(x, y)))


def run_data_structures(screen):
    clock = pygame.time.Clock()

    stack = []
    queue = []
    linked_list = []
    bst_values = []

    number = 1
    message = "Use buttons to interact with Stack, Queue, Linked List and BST."

    buttons = {
        "Stack Push": pygame.Rect(40, 560, 120, 40),
        "Stack Pop": pygame.Rect(170, 560, 120, 40),
        "Enqueue": pygame.Rect(300, 560, 120, 40),
        "Dequeue": pygame.Rect(430, 560, 120, 40),
        "LL Insert": pygame.Rect(560, 560, 120, 40),
        "LL Delete": pygame.Rect(690, 560, 120, 40),
        "BST Insert": pygame.Rect(820, 560, 120, 40),
        "Back": pygame.Rect(875, 30, 90, 40)
    }

    running = True
    while running:
        screen.fill(GRAY)

        draw_text(screen, "Phase 1: Data Structure Playground", 260, 30)
        draw_text(screen, message, 180, 75, SMALL_FONT)

        draw_stack(screen, stack)
        draw_queue(screen, queue)
        draw_linked_list(screen, linked_list)
        draw_bst(screen, bst_values)

        for text, rect in buttons.items():
            draw_button(screen, text, rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                if buttons["Stack Push"].collidepoint(pos):
                    stack.append(number)
                    message = f"Pushed {number} into stack."
                    number += 1

                elif buttons["Stack Pop"].collidepoint(pos):
                    if stack:
                        removed = stack.pop()
                        message = f"Popped {removed} from stack."
                    else:
                        message = "Stack is empty."

                elif buttons["Enqueue"].collidepoint(pos):
                    queue.append(number)
                    message = f"Enqueued {number} into queue."
                    number += 1

                elif buttons["Dequeue"].collidepoint(pos):
                    if queue:
                        removed = queue.pop(0)
                        message = f"Dequeued {removed} from queue."
                    else:
                        message = "Queue is empty."

                elif buttons["LL Insert"].collidepoint(pos):
                    linked_list.append(number)
                    message = f"Inserted {number} into linked list."
                    number += 1

                elif buttons["LL Delete"].collidepoint(pos):
                    if linked_list:
                        removed = linked_list.pop()
                        message = f"Deleted {removed} from linked list."
                    else:
                        message = "Linked list is empty."

                elif buttons["BST Insert"].collidepoint(pos):
                    value = number
                    bst_values.append(value)
                    message = f"Inserted {value} into BST."
                    number += 1

                elif buttons["Back"].collidepoint(pos):
                    running = False

        pygame.display.flip()
        clock.tick(60)