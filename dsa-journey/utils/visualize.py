"""
Visualization Helpers
=====================

The cardinal rule of this journey: never manipulate data you cannot see.

These helpers exist so that every structure — stack, queue, tree, graph —
can show itself at every meaningful moment. When you push onto a stack,
you should *see* the stack grow. When you pop, you should *see* it shrink.

The visualizations here are deliberately simple: ASCII art, printed to the
terminal. No libraries to install, no windows to manage. Just the data,
made visible.
"""


def show_stack(stack, label="Stack"):
    """
    Render a stack as a vertical tower of boxes, top item on top.

    Example output:

        Stack
        ┌─────────┐
        │  cherry  │  ← top
        ├─────────┤
        │  banana  │
        ├─────────┤
        │  apple   │
        └─────────┘

    If the stack is empty, it says so plainly. No shame in an empty stack —
    it just means you haven't started yet, or you've finished cleanly.
    """
    print(f"\n  {label}")

    if not stack:
        print("  (empty)")
        return

    # Find the widest item so we can size the box.
    width = max(len(str(item)) for item in stack) + 4

    # We print top-to-bottom, so reverse the list (index 0 is the bottom).
    items = list(reversed(stack))

    for i, item in enumerate(items):
        cell = str(item).center(width)

        if i == 0:
            print(f"  ┌{'─' * width}┐")
            print(f"  │{cell}│  ← top")
        else:
            print(f"  ├{'─' * width}┤")
            print(f"  │{cell}│")

    print(f"  └{'─' * width}┘")


def show_step(step_number, action, detail=""):
    """
    Print a labeled step marker to narrate what's happening.

    Usage:
        show_step(1, "Push", "apple")
        show_step(2, "Pop")
    """
    detail_str = f" → {detail}" if detail else ""
    print(f"\n{'─' * 40}")
    print(f"  Step {step_number}: {action}{detail_str}")
    print(f"{'─' * 40}")


def show_array(array, label="Array", highlight_indices=None):
    """
    Render an array as a horizontal row of boxes.
    Optionally highlight specific indices with markers.

    Example output:

        Array
        ┌───┬───┬───┬───┬───┐
        │ 3 │ 1 │ 4 │ 1 │ 5 │
        └───┴───┴───┴───┴───┘
              ^           ^
    """
    if highlight_indices is None:
        highlight_indices = set()

    print(f"\n  {label}")

    if not array:
        print("  (empty)")
        return

    width = max(len(str(item)) for item in array) + 2

    # Top border
    print("  ┌" + "┬".join(["─" * width] * len(array)) + "┐")

    # Values
    cells = [str(item).center(width) for item in array]
    print("  │" + "│".join(cells) + "│")

    # Bottom border
    print("  └" + "┴".join(["─" * width] * len(array)) + "┘")

    # Highlight markers
    if highlight_indices:
        markers = []
        for i in range(len(array)):
            if i in highlight_indices:
                markers.append("^".center(width))
            else:
                markers.append(" " * width)
        print("   " + " ".join(markers))


# ── Quick self-test ──────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Testing show_stack:")
    show_stack(["apple", "banana", "cherry"])

    print("\nTesting show_array:")
    show_array([3, 1, 4, 1, 5], highlight_indices={1, 4})

    print("\nTesting empty structures:")
    show_stack([])
    show_array([])
