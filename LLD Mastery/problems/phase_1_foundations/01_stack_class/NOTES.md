# Problem 01: Design a Stack Class (TikTok)

## 1. The Core Problem in Plain English
At first glance, building a Stack (`push`, `pop`, `peek`, `is_empty`) sounds trivial—Python's built-in `list` already has `.append()` and `.pop()`.

So why do companies like TikTok ask this in an LLD interview? Because they aren't testing if you know LIFO (Last-In, First-Out). They are testing **how you design a reusable, safe, production-grade abstraction** when requirements expand: bounded capacity, $O(1)$ `get_min()`/`get_max()` queries, custom overflow/underflow errors, generic typing, and optional thread safety.

Think of a physical stack of cafeteria trays: you only ever touch the top tray, the dispenser spring has a maximum height limit, and if someone asks "what's the lightest tray currently in the stack?", you shouldn't have to unload every single tray onto the floor to find out.

---

## 2. Clarifying Questions & Locked Constraints
Before writing a single line of code, here are the constraints we locked in:
1. **Generics & Type Safety**: The stack should support any comparable type `T` (`int`, `float`, `str`, or custom objects) via Python `TypeVar` and `Generic[T]`.
2. **Capacity Control**: Support both unbounded stacks (`capacity=None`) and bounded stacks (`capacity=N`), raising a domain-specific `StackOverflowError` rather than silently dropping items.
3. **$O(1)$ Auxiliary Queries**: `get_min()` must run in $O(1)$ time without scanning the stack.
4. **Explicit Error Semantics**: Calling `pop()`, `peek()`, or `get_min()` on an empty stack must raise a clear `StackUnderflowError` instead of leaking raw `IndexError`.
5. **Single-Process Thread Safety**: Optional lock protection (`thread_safe=True`) so concurrent producers/consumers don't corrupt internal state.

---

## 3. Key Architectural Decisions & Trade-offs (The "Why")

### Decision 1: Backing Storage — Python `list` vs. `collections.deque` vs. Custom Linked List
- **Decision**: Use Python's dynamic array (`list`) encapsulated inside a `Stack[T]` class.
- **Alternatives Considered**:
  1. `collections.deque` (doubly-linked list of blocks)
  2. Custom `Node(val, next)` singly-linked list
- **Why Rejected**:
  - *Custom Linked List*: Every `push()` allocates a brand-new `Node` object on the heap, adding pointer overhead and hurting CPU cache locality.
  - *`collections.deque`*: Optimized for $O(1)$ operations at *both* ends. Since a stack only touches one end, `list.append()` and `list.pop()` give amortized $O(1)$ performance with lower memory overhead and contiguous cache-friendly storage.

### Decision 2: $O(1)$ Minimum Tracking — Tuple State vs. Auxiliary Min-Stack
- **Decision**: Maintain a secondary compressed `_min_stack: list[tuple[T, int]]` storing `(min_value, count)`.
- **Alternatives Considered**:
  1. Scanning `min(self._items)` on every `get_min()` call.
  2. Storing `(value, current_min)` pairs for *every* element pushed.
- **Why Rejected**:
  - *Scanning*: Violates our $O(1)$ constraint ($O(N)$ per query).
  - *Per-element tuple*: Wastes $O(N)$ extra space even when the same minimum repeats 10,000 times. Storing `(min_value, count)` keeps worst-case $O(1)$ time while compressing duplicate minimums to $O(1)$ space.

### Decision 3: Custom Domain Exceptions vs. Returning `None`
- **Decision**: Define `StackError`, `StackOverflowError`, and `StackUnderflowError`.
- **Alternatives Considered**: Returning `None` when `pop()` is called on an empty stack.
- **Why Rejected**: If a user legitimately pushes `None` onto the stack, returning `None` on empty makes it impossible to distinguish "stack is empty" from "popped value was `None`." Domain exceptions make failure states unambiguous.

---

## 4. Design Patterns Used
- **Encapsulation / Information Hiding**: Internal lists (`_items`, `_min_stack`) are strictly private so callers cannot accidentally call `stack.insert(0, x)` and break LIFO invariants.
- **Null Object / No-Op Context Manager**: For optional thread safety, we use `threading.RLock()` when `thread_safe=True` and `contextlib.nullcontext()` when `thread_safe=False`, avoiding duplicate locking code or `if self._lock:` branches in every method.

---

## 5. Class & Interaction Blueprint
```text
+---------------------------------------------------+
|                   Stack[T]                        |
+---------------------------------------------------+
| - _items: list[T]                                 |
| - _min_stack: list[tuple[T, int]]                 |
| - _capacity: int | None                           |
| - _lock: RLock | nullcontext                      |
+---------------------------------------------------+
| + push(item: T) -> None                           |
| + pop() -> T                                      |
| + peek() -> T                                     |
| + get_min() -> T                                  |
| + is_empty() -> bool                              |
| + is_full() -> bool                               |
| + __len__() -> int                                |
+---------------------------------------------------+
```

---

## Interview Follow-Up Curveballs
1. **What if we also need `pop_min()` in $O(1)$ or $O(\log N)$ time?**
   - *How our design adapts*: A standard stack cannot remove from the middle in $O(1)$ using a single array. We would evolve the backing storage into a Doubly Linked List paired with a Min-Heap (or `SortedDict`), keeping `push`/`pop` at $O(\log N)$ while enabling $O(\log N)$ `pop_min()`.
2. **What if items stored in the stack are custom objects like `Order(id, price)` that aren't directly comparable?**
   - *How our design adapts*: Inject an optional `key: Callable[[T], Any] = lambda x: x` parameter into `Stack.__init__` (just like Python's built-in `sorted()`), keeping the core class unchanged (Open/Closed Principle).
3. **Why did we choose `RLock` instead of a standard `Lock`?**
   - *How our design adapts*: Inside `pop()`, we call `self.is_empty()`. If both `pop()` and `is_empty()` acquire the lock, a standard `threading.Lock` would deadlock the thread on itself! `RLock` (Reentrant Lock) allows the same thread to re-acquire the lock safely.
