import threading
import unittest
from solution import Stack, StackOverflowError, StackUnderflowError


class TestStackLLD(unittest.TestCase):
    def test_lifo_and_min_tracking(self) -> None:
        s = Stack[int]()
        s.push(5)
        s.push(2)
        s.push(2)
        s.push(1)
        self.assertEqual(s.get_min(), 1)
        self.assertEqual(s.pop(), 1)
        self.assertEqual(s.get_min(), 2)
        self.assertEqual(s.pop(), 2)
        # Duplicate min should still be tracked accurately
        self.assertEqual(s.get_min(), 2)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(s.get_min(), 5)

    def test_bounded_overflow_and_underflow(self) -> None:
        s = Stack[str](capacity=2)
        with self.assertRaises(StackUnderflowError):
            s.pop()
        s.push("a")
        s.push("b")
        self.assertTrue(s.is_full())
        with self.assertRaises(StackOverflowError):
            s.push("c")

    def test_custom_key_comparator(self) -> None:
        tasks = Stack[dict](key=lambda t: t["priority"])
        tasks.push({"name": "low", "priority": 10})
        tasks.push({"name": "urgent", "priority": 1})
        self.assertEqual(tasks.get_min()["name"], "urgent")

    def test_thread_safety(self) -> None:
        s = Stack[int](thread_safe=True)

        def worker(start: int) -> None:
            for i in range(start, start + 100):
                s.push(i)

        threads = [threading.Thread(target=worker, args=(i * 100,)) for i in range(5)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(len(s), 500)
        self.assertEqual(s.get_min(), 0)


if __name__ == "__main__":
    unittest.main()
