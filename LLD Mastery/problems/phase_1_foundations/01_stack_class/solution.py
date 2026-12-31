from __future__ import annotations

from contextlib import nullcontext
import threading
from typing import Any, Callable, Generic, TypeVar

T = TypeVar("T")


class StackError(Exception):
    """Base exception for all stack domain errors."""


class StackOverflowError(StackError):
    """Raised when pushing onto a stack that has reached capacity."""


class StackUnderflowError(StackError):
    """Raised when popping or inspecting an empty stack."""


class Stack(Generic[T]):
    """
    Production-grade generic LIFO Stack with bounded capacity,
    O(1) minimum tracking, and optional reentrant thread safety.
    """

    def __init__(
        self,
        capacity: int | None = None,
        *,
        key: Callable[[T], Any] | None = None,
        thread_safe: bool = False,
    ) -> None:
        if capacity is not None and capacity <= 0:
            raise ValueError("Capacity must be a positive integer.")

        # Decision 1: Contiguous Python list for cache-friendly amortized O(1) push/pop
        self._items: list[T] = []
        # Decision 2: Compressed (min_item, frequency) stack for O(1) get_min()
        self._min_stack: list[tuple[T, int]] = []
        self._capacity = capacity
        self._key = key or (lambda x: x)
        # Reentrant lock prevents self-deadlock when public methods call helper methods
        self._lock = threading.RLock() if thread_safe else nullcontext()

    def push(self, item: T) -> None:
        with self._lock:
            if self.is_full():
                raise StackOverflowError(f"Cannot push {item!r}: stack reached capacity ({self._capacity}).")

            self._items.append(item)

            if not self._min_stack:
                self._min_stack.append((item, 1))
            else:
                current_min, count = self._min_stack[-1]
                item_key = self._key(item)
                min_key = self._key(current_min)
                if item_key < min_key:
                    self._min_stack.append((item, 1))
                elif item_key == min_key:
                    self._min_stack[-1] = (current_min, count + 1)

    def pop(self) -> T:
        with self._lock:
            if self.is_empty():
                raise StackUnderflowError("Cannot pop from an empty stack.")

            item = self._items.pop()
            current_min, count = self._min_stack[-1]
            if self._key(item) == self._key(current_min):
                if count > 1:
                    self._min_stack[-1] = (current_min, count - 1)
                else:
                    self._min_stack.pop()
            return item

    def peek(self) -> T:
        with self._lock:
            if self.is_empty():
                raise StackUnderflowError("Cannot peek into an empty stack.")
            return self._items[-1]

    def get_min(self) -> T:
        with self._lock:
            if self.is_empty():
                raise StackUnderflowError("Cannot get minimum of an empty stack.")
            return self._min_stack[-1][0]

    def is_empty(self) -> bool:
        with self._lock:
            return len(self._items) == 0

    def is_full(self) -> bool:
        with self._lock:
            return self._capacity is not None and len(self._items) >= self._capacity

    def __len__(self) -> int:
        with self._lock:
            return len(self._items)

    def __repr__(self) -> str:
        with self._lock:
            return f"Stack(items={self._items!r}, capacity={self._capacity})"


if __name__ == "__main__":
    print("--- Stack LLD Walkthrough ---")
    stack = Stack[int](capacity=4, thread_safe=True)
    for val in [30, 10, 10, 5]:
        stack.push(val)
        print(f"Pushed {val:<2} -> Top: {stack.peek():<2} | Min: {stack.get_min():<2} | Size: {len(stack)}")

    print(f"Is stack full? {stack.is_full()}")
    popped = stack.pop()
    print(f"Popped {popped:<2} -> New Top: {stack.peek():<2} | New Min: {stack.get_min():<2}")
