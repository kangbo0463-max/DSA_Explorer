from collections import deque
import heapq


def stack_push(stack, value):
    stack.append(value)
    return stack


def stack_pop(stack):
    if not stack:
        return None
    return stack.pop()


def queue_enqueue(queue, value):
    queue.append(value)
    return queue


def queue_dequeue(queue):
    if not queue:
        return None
    return queue.pop(0)


def bubble_sort(array):
    arr = array.copy()
    for i in range(len(arr)):
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def selection_sort(array):
    arr = array.copy()
    for i in range(len(arr)):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


def merge_sort(array):
    arr = array.copy()

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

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


GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}


def bfs(graph, start):
    visited = []
    queue = deque([start])
    seen = {start}

    while queue:
        node = queue.popleft()
        visited.append(node)

        for neighbour in graph[node]:
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)

    return visited


def dfs(graph, start):
    visited = []
    seen = set()

    def visit(node):
        seen.add(node)
        visited.append(node)

        for neighbour in graph[node]:
            if neighbour not in seen:
                visit(neighbour)

    visit(start)
    return visited


def heap_insert(heap, value):
    heapq.heappush(heap, value)
    return heap


def heap_extract_min(heap):
    if not heap:
        return None
    return heapq.heappop(heap)


def dijkstra_grid(grid, start, end):
    rows = len(grid)
    cols = len(grid[0])

    distances = {start: 0}
    previous = {}
    pq = [(0, start)]
    visited = set()

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while pq:
        current_distance, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == end:
            break

        r, c = current

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc
            neighbour = (nr, nc)

            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] == 1:
                    continue

                new_distance = current_distance + 1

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