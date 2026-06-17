"""
DataVizCLI — Data Structures Explorer
An interactive CLI application to explore, operate on, and visualize
four core data structures: Linked List, Stack, Queue, and Binary Search Tree.

Each operation is followed by a live ASCII visualization of the structure.

"""


# ═══════════════════════════════════════════════════════
# NODE CLASSES
# ═══════════════════════════════════════════════════════

class Node:
    """Generic node used by LinkedList, Stack, and Queue."""
    def __init__(self, data):
        self.data = data
        self.next = None


class BSTNode:
    """Node for Binary Search Tree with left and right child pointers."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# ═══════════════════════════════════════════════════════
# LINKED LIST
# ═══════════════════════════════════════════════════════

class LinkedList:
    """
    Singly Linked List.
    Each node holds data and a pointer to the next node.
    The list is accessed from the HEAD pointer.
    """

    def __init__(self):
        self.head = None
        self._size = 0

    def insert_head(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self._size += 1
        return f"Inserted {data} at HEAD."

    def insert_tail(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1
        return f"Inserted {data} at TAIL."

    def insert_at(self, data, position):
        if position < 0 or position > self._size:
            return False, f"Invalid position. Valid range: 0 to {self._size}."
        if position == 0:
            return True, self.insert_head(data)
        new_node = Node(data)
        current = self.head
        for _ in range(position - 1):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self._size += 1
        return True, f"Inserted {data} at position {position}."

    def delete(self, data):
        if not self.head:
            return False, "List is empty."
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return True, f"Deleted {data} from the list."
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True, f"Deleted {data} from the list."
            current = current.next
        return False, f"{data} not found in the list."

    def search(self, data):
        current = self.head
        index = 0
        while current:
            if current.data == data:
                return True, index
            current = current.next
            index += 1
        return False, -1

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
        return "List reversed successfully."

    def size(self):
        return self._size

    def visualize(self):
        print()
        if not self.head:
            print("  HEAD ──> NULL  (list is empty)")
            print()
            return
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        nodes_str = " ──> ".join(f"[ {e} ]" for e in elements)
        print(f"  HEAD ──> {nodes_str} ──> NULL")
        print(f"  (Linked List | size: {self._size})")
        print()


# ═══════════════════════════════════════════════════════
# STACK
# ═══════════════════════════════════════════════════════

class Stack:
    """
    Stack (LIFO — Last In, First Out).
    Implemented internally using linked list nodes.
    New elements are pushed to the TOP; only the TOP can be popped.
    """

    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1
        return f"Pushed {data} onto the stack."

    def pop(self):
        if self.is_empty():
            return None, "Stack Underflow — stack is empty."
        data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return data, f"Popped {data} from the stack."

    def peek(self):
        if self.is_empty():
            return None, "Stack is empty."
        return self.top.data, f"Top element: {self.top.data}"

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def visualize(self):
        print()
        if self.is_empty():
            print("  ┌───────────┐")
            print("  │  (empty)  │")
            print("  └───────────┘")
            print("     Stack")
            print()
            return

        elements = []
        current = self.top
        while current:
            elements.append(str(current.data))
            current = current.next

        cell_w = max(len(e) for e in elements) + 4
        cell_w = max(cell_w, 11)  # minimum width
        bar   = "  ┌" + "─" * cell_w + "┐"
        div   = "  ├" + "─" * cell_w + "┤"
        bot   = "  └" + "─" * cell_w + "┘"

        print(bar)
        for i, el in enumerate(elements):
            tag = "  ← TOP" if i == 0 else ""
            print(f"  │{el.center(cell_w)}│{tag}")
            if i < len(elements) - 1:
                print(div)
        print(bot)
        print(f"  (Stack | LIFO | size: {self._size})")
        print()


# ═══════════════════════════════════════════════════════
# QUEUE
# ═══════════════════════════════════════════════════════

class Queue:
    """
    Queue (FIFO — First In, First Out).
    Implemented internally using linked list nodes.
    Elements are enqueued at the REAR and dequeued from the FRONT.
    """

    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear:
            self.rear.next = new_node
        self.rear = new_node
        if not self.front:
            self.front = new_node
        self._size += 1
        return f"Enqueued {data} at REAR."

    def dequeue(self):
        if self.is_empty():
            return None, "Queue Underflow — queue is empty."
        data = self.front.data
        self.front = self.front.next
        if not self.front:
            self.rear = None
        self._size -= 1
        return data, f"Dequeued {data} from FRONT."

    def peek(self):
        if self.is_empty():
            return None, "Queue is empty."
        return self.front.data, f"Front element: {self.front.data}"

    def is_empty(self):
        return self.front is None

    def size(self):
        return self._size

    def visualize(self):
        print()
        if self.is_empty():
            print("  FRONT ──> [ empty ] <── REAR")
            print()
            return

        elements = []
        current = self.front
        while current:
            elements.append(str(current.data))
            current = current.next

        cells = [f"[ {e} ]" for e in elements]
        row = " ──> ".join(cells)

        # Build pointer labels aligned under first and last cell
        front_mid = len(cells[0]) // 2
        rear_mid  = len(row) - len(cells[-1]) // 2 - 1

        ptr_line   = [" "] * (len(row) + 1)
        label_line = [" "] * (len(row) + 8)

        ptr_line[front_mid] = "↑"
        ptr_line[rear_mid]  = "↑"

        for i, ch in enumerate("FRONT"):
            idx = front_mid - 2 + i
            if 0 <= idx < len(label_line):
                label_line[idx] = ch

        for i, ch in enumerate("REAR"):
            idx = rear_mid - 1 + i
            if 0 <= idx < len(label_line):
                label_line[idx] = ch

        print(f"  {row}")
        print(f"  {''.join(ptr_line)}")
        print(f"  {''.join(label_line)}")
        print(f"  ← dequeue                       enqueue →")
        print(f"  (Queue | FIFO | size: {self._size})")
        print()


# ═══════════════════════════════════════════════════════
# BINARY SEARCH TREE
# ═══════════════════════════════════════════════════════

class BST:
    """
    Binary Search Tree (BST).
    Left subtree contains nodes with values less than the root.
    Right subtree contains nodes with values greater than the root.
    Supports insert, search, delete, three traversals, and ASCII visualization.
    """

    def __init__(self):
        self.root = None

    # ── Insert ──
    def insert(self, data):
        if not self.root:
            self.root = BSTNode(data)
            return True, f"Inserted {data} as root."
        return self._insert(self.root, data)

    def _insert(self, node, data):
        if data == node.data:
            return False, f"{data} already exists in the BST."
        if data < node.data:
            if node.left is None:
                node.left = BSTNode(data)
                return True, f"Inserted {data} to the LEFT of {node.data}."
            return self._insert(node.left, data)
        else:
            if node.right is None:
                node.right = BSTNode(data)
                return True, f"Inserted {data} to the RIGHT of {node.data}."
            return self._insert(node.right, data)

    # ── Search ──
    def search(self, data):
        path = []
        found = self._search(self.root, data, path)
        return found, path

    def _search(self, node, data, path):
        if node is None:
            return False
        path.append(node.data)
        if data == node.data:
            return True
        if data < node.data:
            return self._search(node.left, data, path)
        return self._search(node.right, data, path)

    # ── Delete ──
    def delete(self, data):
        self.root, deleted = self._delete(self.root, data)
        if deleted:
            return True, f"Deleted {data} from the BST."
        return False, f"{data} not found in the BST."

    def _delete(self, node, data):
        if node is None:
            return None, False
        if data < node.data:
            node.left, deleted = self._delete(node.left, data)
        elif data > node.data:
            node.right, deleted = self._delete(node.right, data)
        else:
            # Case 1 & 2: zero or one child
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            # Case 3: two children — replace with inorder successor
            successor = node.right
            while successor.left:
                successor = successor.left
            node.data = successor.data
            node.right, _ = self._delete(node.right, successor.data)
            return node, True
        return node, deleted

    # ── Traversals ──
    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.data)
            self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.data)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.data)

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    # ── ASCII Visualization ──
    def visualize(self):
        print()
        if not self.root:
            print("  (BST is empty)")
            print()
            return
        lines = []
        self._build_lines(self.root, lines, prefix="", is_root=True)
        for line in lines:
            print("  " + line)
        print()
        print(f"  Height   : {self.height()}")
        print(f"  Inorder  : {self.inorder()}  ← always sorted for a valid BST")
        print(f"  Preorder : {self.preorder()}")
        print(f"  Postorder: {self.postorder()}")
        print()

    def _build_lines(self, node, lines, prefix, is_root):
        if node is None:
            return
        if is_root:
            lines.append(f"[ {node.data} ]  ← root")
        children = []
        if node.left is not None:
            children.append(("L", node.left))
        if node.right is not None:
            children.append(("R", node.right))
        for i, (side, child) in enumerate(children):
            is_last = (i == len(children) - 1)
            connector = "└── " if is_last else "├── "
            lines.append(prefix + connector + f"[ {child.data} ]  ({side})")
            extension = "    " if is_last else "│   "
            self._build_lines(child, lines, prefix + extension, False)


# ═══════════════════════════════════════════════════════
# CLI — SUB MENUS
# ═══════════════════════════════════════════════════════

def get_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("  Please enter a valid integer.")


def linked_list_menu():
    ll = LinkedList()
    print("\n  ── Linked List Explorer ──")
    ll.visualize()

    while True:
        print("  1. Insert at HEAD")
        print("  2. Insert at TAIL")
        print("  3. Insert at Position")
        print("  4. Delete a Value")
        print("  5. Search a Value")
        print("  6. Reverse the List")
        print("  7. Show Visualization")
        print("  0. Back to Main Menu")
        choice = input("\n  Choice: ").strip()

        if choice == "1":
            val = get_int("  Value to insert: ")
            print(f"\n  {ll.insert_head(val)}")
            ll.visualize()
        elif choice == "2":
            val = get_int("  Value to insert: ")
            print(f"\n  {ll.insert_tail(val)}")
            ll.visualize()
        elif choice == "3":
            val = get_int("  Value to insert: ")
            pos = get_int(f"  Position (0 to {ll.size()}): ")
            ok, msg = ll.insert_at(val, pos)
            print(f"\n  {msg}")
            ll.visualize()
        elif choice == "4":
            val = get_int("  Value to delete: ")
            ok, msg = ll.delete(val)
            print(f"\n  {msg}")
            ll.visualize()
        elif choice == "5":
            val = get_int("  Value to search: ")
            found, idx = ll.search(val)
            if found:
                print(f"\n  ✓ Found {val} at index {idx}.")
            else:
                print(f"\n  ✗ {val} not found in the list.")
            ll.visualize()
        elif choice == "6":
            print(f"\n  {ll.reverse()}")
            ll.visualize()
        elif choice == "7":
            ll.visualize()
        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


def stack_menu():
    stack = Stack()
    print("\n  ── Stack Explorer ──")
    stack.visualize()

    while True:
        print("  1. Push")
        print("  2. Pop")
        print("  3. Peek (Top Element)")
        print("  4. Check if Empty")
        print("  5. Show Visualization")
        print("  0. Back to Main Menu")
        choice = input("\n  Choice: ").strip()

        if choice == "1":
            val = get_int("  Value to push: ")
            print(f"\n  {stack.push(val)}")
            stack.visualize()
        elif choice == "2":
            data, msg = stack.pop()
            print(f"\n  {msg}")
            stack.visualize()
        elif choice == "3":
            data, msg = stack.peek()
            print(f"\n  {msg}")
        elif choice == "4":
            print(f"\n  Stack is {'empty' if stack.is_empty() else 'not empty'}."
                  f" Size: {stack.size()}")
        elif choice == "5":
            stack.visualize()
        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


def queue_menu():
    queue = Queue()
    print("\n  ── Queue Explorer ──")
    queue.visualize()

    while True:
        print("  1. Enqueue (add to REAR)")
        print("  2. Dequeue (remove from FRONT)")
        print("  3. Peek (Front Element)")
        print("  4. Check if Empty")
        print("  5. Show Visualization")
        print("  0. Back to Main Menu")
        choice = input("\n  Choice: ").strip()

        if choice == "1":
            val = get_int("  Value to enqueue: ")
            print(f"\n  {queue.enqueue(val)}")
            queue.visualize()
        elif choice == "2":
            data, msg = queue.dequeue()
            print(f"\n  {msg}")
            queue.visualize()
        elif choice == "3":
            data, msg = queue.peek()
            print(f"\n  {msg}")
        elif choice == "4":
            print(f"\n  Queue is {'empty' if queue.is_empty() else 'not empty'}."
                  f" Size: {queue.size()}")
        elif choice == "5":
            queue.visualize()
        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


def bst_menu():
    bst = BST()
    print("\n  ── Binary Search Tree Explorer ──")
    print("  Tip: Insert values like 50, 30, 70, 20, 40 to see a balanced tree.")
    bst.visualize()

    while True:
        print("  1. Insert Value")
        print("  2. Search Value")
        print("  3. Delete Value")
        print("  4. Show Traversals")
        print("  5. Show Tree Height")
        print("  6. Show Visualization")
        print("  0. Back to Main Menu")
        choice = input("\n  Choice: ").strip()

        if choice == "1":
            val = get_int("  Value to insert: ")
            ok, msg = bst.insert(val)
            print(f"\n  {msg}")
            bst.visualize()
        elif choice == "2":
            val = get_int("  Value to search: ")
            found, path = bst.search(val)
            if found:
                print(f"\n  ✓ Found {val}.")
            else:
                print(f"\n  ✗ {val} not found.")
            print(f"  Search path: {' → '.join(str(p) for p in path)}")
        elif choice == "3":
            val = get_int("  Value to delete: ")
            ok, msg = bst.delete(val)
            print(f"\n  {msg}")
            bst.visualize()
        elif choice == "4":
            print(f"\n  Inorder   (L → Root → R): {bst.inorder()}")
            print(f"  Preorder  (Root → L → R): {bst.preorder()}")
            print(f"  Postorder (L → R → Root): {bst.postorder()}")
        elif choice == "5":
            print(f"\n  BST Height: {bst.height()}")
        elif choice == "6":
            bst.visualize()
        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


# ═══════════════════════════════════════════════════════
# MAIN MENU
# ═══════════════════════════════════════════════════════

def main():
    while True:
        print("\n" + "=" * 48)
        print("      DataViz CLI — Data Structures Explorer")
        print("=" * 48)
        print("  1. Linked List")
        print("  2. Stack  (LIFO)")
        print("  3. Queue  (FIFO)")
        print("  4. Binary Search Tree (BST)")
        print("  0. Exit")
        print("=" * 48)
        choice = input("  Choose a structure: ").strip()

        if choice == "1":
            linked_list_menu()
        elif choice == "2":
            stack_menu()
        elif choice == "3":
            queue_menu()
        elif choice == "4":
            bst_menu()
        elif choice == "0":
            print("\n  Goodbye!\n")
            break
        else:
            print("  Invalid choice. Enter 0–4.")


if __name__ == "__main__":
    main()
