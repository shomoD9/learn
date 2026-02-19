"""
The Stack, or: The Most Recent Thing Matters Most
==================================================

Imagine you're sitting at a desk. You're writing an essay. The phone rings — you
put the essay down and pick up the phone. While on the call, someone knocks at
the door. You put the phone on hold and answer the door. A delivery. You sign for
it, close the door, pick the phone back up, finish the call, and return to the essay.

You didn't handle those interruptions in the order they arrived. You handled them
in *reverse* order. The last interruption was the first one resolved. The first
thing you were doing — the essay — was the last thing you returned to.

This is a stack.

A stack is a container that enforces a single, elegant rule: **last in, first out.**
The most recently added item is always the first to leave. You can only interact
with the top. You cannot reach into the middle. You cannot rearrange. You push
things on, and you pop things off — always from the top.

This sounds restrictive, and it is. That's the point. The stack's power comes from
what it *refuses* to do. By limiting access to a single point, it guarantees that
nested contexts — interruptions within interruptions, parentheses within parentheses —
are always resolved in the correct order.

Where do you find stacks in the wild?

- **Your browser's back button.** Each page you visit is pushed onto a stack.
  Clicking "back" pops the most recent one off.
- **Undo/redo in every editor.** Each action is pushed; undoing pops.
- **Function calls in every program ever written.** When a function calls another
  function, the caller is pushed onto the "call stack." When the inner function
  finishes, the caller is popped and resumes. This is happening right now, inside
  the Python interpreter running this file.
- **Parentheses matching.** Open parens push, close parens pop.

The stack is humble. It doesn't try to know everything — it only remembers what
happened most recently, and trusts that's enough.

Let's build one.


The Implementation
------------------

A stack needs only four operations:

  push(item)   — place something on top
  pop()        — remove and return the top item
  peek()       — look at the top item without removing it
  is_empty()   — ask whether the stack has anything in it

That's it. Four verbs. Let's write them.
"""

import sys
import os

# ── Let Python find our project root so we can import shared utilities ───
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.visualize import show_stack, show_step


# ─────────────────────────────────────────────────────────────────────────
# The Stack class
# ─────────────────────────────────────────────────────────────────────────

class Stack:
    """
    A stack is, internally, just a list — but with a contract.

    We *could* use a Python list directly (it already has append and pop).
    But wrapping it makes the contract explicit: you may only touch the top.
    The wrapper is the philosophy, not the mechanism.
    """

    def __init__(self):
        """Start with nothing. An empty stack is not a failure — it's a clean slate."""
        self.items = []

    def push(self, item):
        """
        Place an item on top of the stack.

        This is the "entering a new context" operation. You were doing something;
        now you're doing something else on top of it. The old thing waits.

        Time complexity: O(1) — constant time, no matter how tall the stack is.
        Pushing onto a stack of 10 items is exactly as fast as pushing onto a stack
        of 10 million. The stack doesn't need to look at or move anything else.
        """
        self.items.append(item)

    def pop(self):
        """
        Remove and return the top item.

        This is the "resolving the current context" operation. You're done with
        whatever you were doing most recently; now you return to what was underneath.

        Time complexity: O(1) — just like push, popping is instant.
        You don't search, don't shift anything. You just take the top off.

        Raises an error if the stack is empty, because popping from nothing
        is a question without an answer.
        """
        if self.is_empty():
            raise IndexError("Pop from an empty stack — there is no context to return to.")
        return self.items.pop()

    def peek(self):
        """
        Look at the top item without removing it.

        Sometimes you need to know what's on top without disturbing the stack.
        Like glancing at the book on your desk without picking it up.

        Time complexity: O(1)
        """
        if self.is_empty():
            raise IndexError("Peek at an empty stack — there is nothing to see.")
        return self.items[-1]

    def is_empty(self):
        """
        Ask the stack whether it has anything in it.

        Time complexity: O(1)
        """
        return len(self.items) == 0

    def size(self):
        """How many items are currently stacked up?"""
        return len(self.items)


# ─────────────────────────────────────────────────────────────────────────
# Demonstration: Watch the Stack Think
# ─────────────────────────────────────────────────────────────────────────

"""
The Demonstration
-----------------

Let's replay the desk scenario from the opening. You're writing an essay.
The phone rings. Someone knocks at the door. Watch the stack grow and shrink
as contexts are entered and resolved.
"""

if __name__ == "__main__":

    print("=" * 50)
    print("  THE STACK: Nested Interruptions")
    print("=" * 50)

    desk = Stack()

    # ── You sit down to write. ──────────────────────────────────────────

    show_step(1, "Push", "Writing essay")
    desk.push("Writing essay")
    show_stack(desk.items, label="Your attention")

    # ── The phone rings. You put the essay aside. ───────────────────────

    show_step(2, "Push", "Phone call")
    desk.push("Phone call")
    show_stack(desk.items, label="Your attention")

    # ── Someone knocks. You put the phone on hold. ──────────────────────

    show_step(3, "Push", "Answer door")
    desk.push("Answer door")
    show_stack(desk.items, label="Your attention")

    print(f"\n  Currently doing: {desk.peek()}")
    print(f"  Contexts deep:   {desk.size()}")

    # ── You close the door. Back to the phone. ──────────────────────────

    show_step(4, "Pop", "Door handled — returning to previous context")
    removed = desk.pop()
    print(f"  Resolved: {removed}")
    show_stack(desk.items, label="Your attention")

    # ── Call ends. Back to the essay. ───────────────────────────────────

    show_step(5, "Pop", "Call ended — returning to previous context")
    removed = desk.pop()
    print(f"  Resolved: {removed}")
    show_stack(desk.items, label="Your attention")

    # ── Essay finished. ─────────────────────────────────────────────────

    show_step(6, "Pop", "Essay finished — stack cleared")
    removed = desk.pop()
    print(f"  Resolved: {removed}")
    show_stack(desk.items, label="Your attention")

    print(f"\n  Stack empty? {desk.is_empty()}")

    # ─────────────────────────────────────────────────────────────────────

    print("\n" + "=" * 50)
    print("  WHAT JUST HAPPENED")
    print("=" * 50)
    print("""
  Three tasks entered in order:
    1. Essay  →  2. Phone  →  3. Door

  They resolved in reverse order:
    3. Door   →  2. Phone  →  1. Essay

  That's the stack's entire philosophy:
  Last in, first out. The most recent context
  resolves before any older one can resume.

  Every function call your computer makes works
  this way. Right now, Python is using a stack
  to run this very file.
    """)

    # ─────────────────────────────────────────────────────────────────────
    # BIG O — How the Stack Scales
    # ─────────────────────────────────────────────────────────────────────

    print("=" * 50)
    print("  HOW THE STACK SCALES")
    print("=" * 50)
    print("""
  push    → O(1)   Constant. A stack of 10 and a stack of
                    10 million take the same time to push onto.

  pop     → O(1)   Constant. You only ever touch the top.

  peek    → O(1)   Constant. You just look at the top.

  search  → O(n)   The stack doesn't support this natively.
                    If you need to find something buried inside,
                    you have to pop everything off to look.
                    That's not a flaw — it's the trade-off.
                    The stack trades random access for speed
                    and simplicity at the top.

  Think of it this way: a stack of 10 books on your desk is
  exactly as easy to add to or take from as a stack of 10,000.
  You never touch anything but the top.
    """)
