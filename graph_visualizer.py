import pygame
from collections import deque

pygame.font.init()

FONT = pygame.font.SysFont(None, 34)
SMALL_FONT = pygame.font.SysFont(None, 24)

BLACK = (20, 20, 20)
GRAY = (235, 235, 235)
BLUE = (90, 150, 240)
GREEN = (120, 220, 140)
RED = (240, 100, 100)
YELLOW = (250, 220, 120)


GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}

POSITIONS = {
    "A": (500, 130),
    "B": (330, 270),
    "C": (670, 270),
    "D": (250, 450),
    "E": (500, 450),
    "F": (750, 450)
}


def draw_text(screen, text, x, y, font=FONT, color=BLACK):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def draw_button(screen, text, rect):
    pygame.draw.rect(screen, YELLOW, rect, border_radius=8)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=8)
    image = SMALL_FONT.render(text, True, BLACK)
    screen.blit(image, image.get_rect(center=rect.center))


def get_clicked_node(pos):
    mx, my = pos
    for node, (x, y) in POSITIONS.items():
        distance = ((mx - x) ** 2 + (my - y) ** 2) ** 0.5
        if distance <= 32:
            return node
    return None


def bfs_order(start):
    visited = []
    queue = deque([start])
    seen = {start}

    while queue:
        node = queue.popleft()
        visited.append(node)

        for neighbour in GRAPH[node]:
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)

    return visited


def dfs_order(start):
    visited = []
    seen = set()

    def dfs(node):
        seen.add(node)
        visited.append(node)

        for neighbour in GRAPH[node]:
            if neighbour not in seen:
                dfs(neighbour)

    dfs(start)
    return visited


def draw_graph(screen, visited, current):
    for node, neighbours in GRAPH.items():
        x1, y1 = POSITIONS[node]
        for neighbour in neighbours:
            x2, y2 = POSITIONS[neighbour]
            pygame.draw.line(screen, BLACK, (x1, y1), (x2, y2), 3)

    for node, pos in POSITIONS.items():
        if node == current:
            color = RED
        elif node in visited:
            color = GREEN
        else:
            color = BLUE

        pygame.draw.circle(screen, color, pos, 32)
        pygame.draw.circle(screen, BLACK, pos, 32, 3)

        image = FONT.render(node, True, BLACK)
        screen.blit(image, image.get_rect(center=pos))


def run_graph_visualizer(screen):
    clock = pygame.time.Clock()

    start_node = "A"
    mode = "None"
    order = []
    visited = []
    current = None
    index = 0
    message = "Click a node to select start, then run BFS or DFS."

    buttons = {
        "BFS": pygame.Rect(220, 560, 100, 40),
        "DFS": pygame.Rect(340, 560, 100, 40),
        "Reset": pygame.Rect(460, 560, 100, 40),
        "Back": pygame.Rect(875, 30, 90, 40)
    }

    running = True
    while running:
        screen.fill(GRAY)

        draw_text(screen, "Phase 2: Graph Traversal Visualizer", 270, 30)
        draw_text(screen, message, 260, 75, SMALL_FONT)
        draw_text(screen, f"Start Node: {start_node}", 80, 120, SMALL_FONT)
        draw_text(screen, f"Mode: {mode}", 80, 150, SMALL_FONT)
        draw_text(screen, "Visited: " + " -> ".join(visited), 80, 510, SMALL_FONT)

        if order and index < len(order):
            current = order[index]
            if current not in visited:
                visited.append(current)
            index += 1
            pygame.time.delay(500)
        elif order and index >= len(order):
            current = None
            message = f"{mode} completed."

        draw_graph(screen, visited, current)

        for text, rect in buttons.items():
            draw_button(screen, text, rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                clicked = get_clicked_node(pos)
                if clicked:
                    start_node = clicked
                    order = []
                    visited = []
                    current = None
                    index = 0
                    message = f"Selected start node: {start_node}"

                elif buttons["BFS"].collidepoint(pos):
                    mode = "BFS"
                    order = bfs_order(start_node)
                    visited = []
                    index = 0
                    message = "BFS is running."

                elif buttons["DFS"].collidepoint(pos):
                    mode = "DFS"
                    order = dfs_order(start_node)
                    visited = []
                    index = 0
                    message = "DFS is running."

                elif buttons["Reset"].collidepoint(pos):
                    mode = "None"
                    order = []
                    visited = []
                    current = None
                    index = 0
                    message = "Graph reset."

                elif buttons["Back"].collidepoint(pos):
                    running = False

        pygame.display.flip()
        clock.tick(60)