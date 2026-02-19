"""
Exploration: The Undo History
==============================

Here's something you use every single day without thinking about it: Ctrl+Z.

Every text editor, every design tool, every spreadsheet — they all let you undo.
And the way they do it is a stack. Every action you perform gets pushed onto an
"undo stack." When you hit undo, the most recent action is popped off and reversed.

But here's where it gets interesting: when you undo, that action gets pushed onto
a *second* stack — the "redo stack." If you change your mind about the undo, you
can redo it by popping from the redo stack.

Two stacks, working in tandem, give you time travel.

There's a catch, though: if you undo a few steps and then do something *new*,
the redo stack is destroyed. You've branched the timeline. The old future is gone.
This is a design choice — not a technical limitation. Some editors (like Emacs)
keep the full undo tree. But the two-stack model says: there is one past and one
future, and acting in the present erases the old future.

Let's build it and watch it work.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from utils.visualize import show_stack, show_step


class UndoRedoEditor:
    """
    A tiny text editor that tracks every action on an undo stack
    and supports redo via a second stack.
    """

    def __init__(self):
        self.document = ""
        self.undo_stack = []   # Past actions we can reverse
        self.redo_stack = []   # Undone actions we can redo

    def type_text(self, text):
        """
        Typing is an action. We record what was added so we can undo it.
        Any new action destroys the redo future — you've branched the timeline.
        """
        self.undo_stack.append(("add", text))
        self.redo_stack.clear()       # The old future is gone.
        self.document += text

    def undo(self):
        """
        Reverse the most recent action. Move it to the redo stack
        in case we want it back.
        """
        if not self.undo_stack:
            print("  ⚠ Nothing to undo.")
            return

        action, text = self.undo_stack.pop()
        self.redo_stack.append((action, text))

        if action == "add":
            # Remove the text that was added
            self.document = self.document[: -len(text)]

    def redo(self):
        """
        Re-apply the most recently undone action.
        """
        if not self.redo_stack:
            print("  ⚠ Nothing to redo.")
            return

        action, text = self.redo_stack.pop()
        self.undo_stack.append((action, text))

        if action == "add":
            self.document += text

    def show_state(self):
        """Show everything: the document and both stacks."""
        print(f'\n  Document: "{self.document}"')
        # For the stack display, we show just the text portions
        undo_items = [text for _, text in self.undo_stack]
        redo_items = [text for _, text in self.redo_stack]
        show_stack(undo_items, label="Undo Stack (the past)")
        show_stack(redo_items, label="Redo Stack (the future)")


# ─────────────────────────────────────────────────────────────────────────
# Watch It Work
# ─────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":

    print("=" * 50)
    print("  UNDO/REDO: Two Stacks as Time Travel")
    print("=" * 50)

    editor = UndoRedoEditor()

    # ── Type some words ─────────────────────────────────────────────────

    show_step(1, "Type", "Hello")
    editor.type_text("Hello")
    editor.show_state()

    show_step(2, "Type", " beautiful")
    editor.type_text(" beautiful")
    editor.show_state()

    show_step(3, "Type", " world")
    editor.type_text(" world")
    editor.show_state()

    # ── Now undo twice ──────────────────────────────────────────────────

    show_step(4, "Undo", "Remove ' world'")
    editor.undo()
    editor.show_state()

    show_step(5, "Undo", "Remove ' beautiful'")
    editor.undo()
    editor.show_state()

    # ── Redo once — bring back ' beautiful' ─────────────────────────────

    show_step(6, "Redo", "Restore ' beautiful'")
    editor.redo()
    editor.show_state()

    # ── Now type something new — this erases the redo future ────────────

    show_step(7, "Type", " strange")
    print("\n  ⚡ Typing something new — the redo future is destroyed.")
    editor.type_text(" strange")
    editor.show_state()

    show_step(8, "Redo?", "Try to redo — but the future is gone")
    editor.redo()

    # ─────────────────────────────────────────────────────────────────────

    print("\n" + "=" * 50)
    print("  WHAT JUST HAPPENED")
    print("=" * 50)
    print("""
  Two stacks gave us time travel:

  • The UNDO stack remembers what you did (the past).
  • The REDO stack remembers what you un-did (a possible future).

  When you undo: pop from undo, push to redo.
  When you redo: pop from redo, push to undo.
  When you do something new: clear redo (the old future is gone).

  This is the exact mechanism behind Ctrl+Z in nearly every
  application you use. Two simple stacks. That's it.

  Notice the philosophical choice: doing something new destroys
  the redo history. The editor says: "You've acted in the present.
  The old future no longer applies." Some systems (like Emacs)
  disagree and keep a full undo tree. The two-stack model is a
  *claim* — that one timeline is enough.
    """)
