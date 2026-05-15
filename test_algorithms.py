import unittest

from algorithms import (
    stack_push,
    stack_pop,
    queue_enqueue,
    queue_dequeue,
    bubble_sort,
    selection_sort,
    merge_sort,
    bfs,
    dfs,
    heap_insert,
    heap_extract_min,
    dijkstra_grid,
    GRAPH
)


class TestDataStructures(unittest.TestCase):

    def test_stack_push_pop(self):
        stack = []
        stack_push(stack, 1)
        stack_push(stack, 2)
        stack_push(stack, 3)

        self.assertEqual(stack_pop(stack), 3)
        self.assertEqual(len(stack), 2)

    def test_queue_enqueue_dequeue(self):
        queue = []
        queue_enqueue(queue, 1)
        queue_enqueue(queue, 2)
        queue_enqueue(queue, 3)

        self.assertEqual(queue_dequeue(queue), 1)
        self.assertEqual(len(queue), 2)


class TestSortingAlgorithms(unittest.TestCase):

    def test_bubble_sort(self):
        self.assertEqual(bubble_sort([5, 3, 8, 1, 2]), [1, 2, 3, 5, 8])

    def test_selection_sort(self):
        self.assertEqual(selection_sort([5, 3, 8, 1, 2]), [1, 2, 3, 5, 8])

    def test_merge_sort(self):
        self.assertEqual(merge_sort([9, 4, 6, 2, 1]), [1, 2, 4, 6, 9])


class TestGraphAlgorithms(unittest.TestCase):

    def test_bfs_from_a(self):
        result = bfs(GRAPH, "A")
        self.assertEqual(result[0], "A")
        self.assertIn("B", result)
        self.assertIn("C", result)

    def test_dfs_from_a(self):
        result = dfs(GRAPH, "A")
        self.assertEqual(result[0], "A")
        self.assertIn("D", result)
        self.assertIn("F", result)


class TestHeapAlgorithms(unittest.TestCase):

    def test_heap_insert_extract(self):
        heap = []
        heap_insert(heap, 10)
        heap_insert(heap, 3)
        heap_insert(heap, 7)

        self.assertEqual(heap_extract_min(heap), 3)
        self.assertEqual(heap_extract_min(heap), 7)


class TestPathfinding(unittest.TestCase):

    def test_dijkstra_grid(self):
        grid = [
            [0, 0, 0],
            [1, 1, 0],
            [0, 0, 0]
        ]

        path = dijkstra_grid(grid, (0, 0), (2, 2))

        self.assertEqual(path[0], (0, 0))
        self.assertEqual(path[-1], (2, 2))
        self.assertTrue(len(path) > 0)


if __name__ == "__main__":
    unittest.main()