class Node:
    def __init__(self, action):
        self.action = action
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, action):
        new_node = Node(action)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        val = self.top.data if hasattr(self.top, "data") else self.top.action
        self.top = self.top.next
        return val

    def is_empty(self):
        return self.top is None


class TextEditor:
    def __init__(self):
        self.text = ""
        self.undo_st = Stack()
        self.redo_st = Stack()

    def write(self, new_word):
        self.undo_st.push(self.text)
        self.text = self.text + new_word
        # New edit clears redo history
        self.redo_st = Stack()
        print("Typed ->", repr(self.text))

    def undo(self):
        if self.undo_st.is_empty():
            print("Nothing to undo")
            return
        self.redo_st.push(self.text)
        self.text = self.undo_st.pop()
        print("Undo  ->", repr(self.text))

    def redo(self):
        if self.redo_st.is_empty():
            print("Nothing to redo")
            return
        self.undo_st.push(self.text)
        self.text = self.redo_st.pop()
        print("Redo  ->", repr(self.text))


ed = TextEditor()

ed.write("Hello ")
ed.write("World")
ed.write("!!!")

print()
ed.undo()
ed.undo()

print()
ed.redo()

print()
ed.write(" Python")
ed.redo()