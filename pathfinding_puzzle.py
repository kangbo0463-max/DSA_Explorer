import pygame
import heapq

pygame.font.init()

FONT = pygame.font.SysFont(None, 34)
SMALL_FONT = pygame.font.SysFont(None, 24)

BLACK = (20, 20, 20)
GRAY = (235, 235, 235)
WHITE = (255, 255, 255)
BLUE = (90, 150, 240)
GREEN = (120, 220, 140)
RED = (240, 100, 100)
YELLOW = (250, 220, 120)
DARK = (80, 80, 80)
PURPLE = (180, 140, 240)

ROWS = 10
COLS = 15
CELL_SIZE = 40
GRID_X = 180
GRID_Y = 120


def draw_text(screen, text, x, y, font=FONT, color=BLACK):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def draw_button(screen, text, rect):
    pygame.draw.rect(screen, YELLOW, rect, border_radius=8)
    pygame.draw.rect(screen, BLACK, rect, 2, border_radius=8)
    image = SMALL_FONT.render(text, True, BLACK)
    screen.blit(image, image.get_rect(center=rect.center))


def dijkstra(grid, start, end):
    pq = [(0, start)]
    distances = {start: 0}
    previous = {}
    visited = set()

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while pq:
        distance, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == end:
            break

        r, c = current

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < ROWS and 0 <= nc < COLS:
                if grid[nr][nc] == 1:
                    continue

                new_distance = distance + 1
                neighbour = (nr, nc)

                if neighbour not in distances or new_distance < distances[neighbour]:
                    distances[neighbour] = new_distance
                    previous[neighbour] = current
                    heapq.heappush(pq, (new_distance, neighbour))

    if end not in distances:
        return []

    path = []
    current = end

    while current != start:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()
    return path


def draw_grid(screen, grid, start, end, path):
    for r in range(ROWS):
        for c in range(COLS):
            x = GRID_X + c * CELL_SIZE
            y = GRID_Y + r * CELL_SIZE

            cell = (r, c)

            if cell == start:
                color = GREEN
            elif cell == end:
                color = RED
            elif cell in path:
                color = PURPLE
            elif grid[r][c] == 1:
                color = DARK
            else:
                color = WHITE

            pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(screen, BLACK, (x, y, CELL_SIZE, CELL_SIZE), 1)


def get_cell(pos):
    mx, my = pos

    if GRID_X <= mx < GRID_X + COLS * CELL_SIZE and GRID_Y <= my < GRID_Y + ROWS * CELL_SIZE:
        col = (mx - GRID_X) // CELL_SIZE
        row = (my - GRID_Y) // CELL_SIZE
        return row, col

    return None


def run_pathfinding_puzzle(screen):
    clock = pygame.time.Clock()

    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    start = (0, 0)
    end = (ROWS - 1, COLS - 1)
    path = []

    mode = "Obstacle"
    message = "Click cells to add obstacles. Use Dijkstra to find shortest path."

    buttons = {
        "Set Start": pygame.Rect(110, 560, 120, 40),
        "Set End": pygame.Rect(250, 560, 120, 40),
        "Obstacle": pygame.Rect(390, 560, 120, 40),
        "Run Dijkstra": pygame.Rect(530, 560, 150, 40),
        "Reset": pygame.Rect(700, 560, 100, 40),
        "Back": pygame.Rect(875, 30, 90, 40)
    }

    running = True
    while running:
        screen.fill(GRAY)

        draw_text(screen, "Phase 3: Pathfinding Puzzle - Dijkstra", 250, 30)
        draw_text(screen, message, 220, 75, SMALL_FONT)
        draw_text(screen, f"Current Mode: {mode}", 420, 100, SMALL_FONT)

        draw_grid(screen, grid, start, end, path)

        for text, rect in buttons.items():
            draw_button(screen, text, rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                cell = get_cell(pos)

                if cell:
                    r, c = cell

                    if mode == "Start":
                        start = cell
                        grid[r][c] = 0
                        path = []
                        message = f"Start set to {cell}."

                    elif mode == "End":
                        end = cell
                        grid[r][c] = 0
                        path = []
                        message = f"End set to {cell}."

                    elif mode == "Obstacle":
                        if cell != start and cell != end:
                            grid[r][c] = 1 - grid[r][c]
                            path = []
                            message = "Obstacle toggled."

                elif buttons["Set Start"].collidepoint(pos):
                    mode = "Start"
                    message = "Click a grid cell to set start."

                elif buttons["Set End"].collidepoint(pos):
                    mode = "End"
                    message = "Click a grid cell to set end."

                elif buttons["Obstacle"].collidepoint(pos):
                    mode = "Obstacle"
                    message = "Click cells to add or remove obstacles."

                elif buttons["Run Dijkstra"].collidepoint(pos):
                    path = dijkstra(grid, start, end)

                    if path:
                        message = f"Shortest path found. Path length: {len(path)}."
                    else:
                        message = "No path found."

                elif buttons["Reset"].collidepoint(pos):
                    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                    start = (0, 0)
                    end = (ROWS - 1, COLS - 1)
                    path = []
                    mode = "Obstacle"
                    message = "Grid reset."

                elif buttons["Back"].collidepoint(pos):
                    running = False

        pygame.display.flip()
        clock.tick(60)