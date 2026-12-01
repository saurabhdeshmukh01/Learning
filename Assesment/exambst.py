class Node:
    def __init__(self, score):
        self.score = score
        self.left = None
        self.right = None


class ExamBST:
    def __init__(self):
        self.root = None

    # 1. Insert score into BST
    def insert(self, score):
        self.root = self._insert(self.root, score)

    def _insert(self, node, score):
        if node is None:
            return Node(score)
        if score < node.score:
            node.left = self._insert(node.left, score)
        else:
            node.right = self._insert(node.right, score)
        return node

    # 2. Display scores in ascending order (Inorder Traversal)
    def display_ascending(self):
        print("Scores (Ascending):", end=" ")
        self._inorder(self.root)
        print()

    def _inorder(self, node):
        if node is not None:
            self._inorder(node.left)
            print(node.score, end=" ")
            self._inorder(node.right)

    # 3. Find highest and lowest scores
    def find_highest_lowest(self):
        if self.root is None:
            print("Tree is empty.")
            return
        low = self.root
        while low.left is not None:
            low = low.left

        high = self.root
        while high.right is not None:
            high = high.right

        print(f"Lowest Score: {low.score} | Highest Score: {high.score}")

    # 4. Count students scoring above 50
    def count_above_50(self):
        count = self._count_gt50(self.root)
        print(f"Students scoring above 50: {count}")
        return count

    def _count_gt50(self, node):
        if node is None:
            return 0
        c = 1 if node.score > 50 else 0
        return c + self._count_gt50(node.left) + self._count_gt50(node.right)

    # 5. Search for a particular score
    def search(self, key):
        found = self._search(self.root, key)
        print(f"Search {key}: {'Found' if found else 'Not Found'}")
        return found

    def _search(self, node, key):
        if node is None:
            return False
        if node.score == key:
            return True
        if key < node.score:
            return self._search(node.left, key)
        return self._search(node.right, key)

    # 6. Delete a node (handles 0, 1, and 2 children)
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.score:
            node.left = self._delete(node.left, key)
        elif key > node.score:
            node.right = self._delete(node.right, key)
        else:
            # Case 1 & 2: 0 or 1 child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Case 3: 2 children -> replace with Inorder Successor (right subtree min)
            succ = node.right
            while succ.left is not None:
                succ = succ.left
            node.score = succ.score
            node.right = self._delete(node.right, succ.score)
        return node

    # 7. Find average of all scores
    def find_average(self):
        total, count = self._sum_count(self.root)
        if count == 0:
            print("Tree is empty.")
            return 0
        avg = total / count
        print(f"Average Score: {avg:.2f} (Sum: {total}, Count: {count})")
        return avg

    def _sum_count(self, node):
        if node is None:
            return 0, 0
        ls, lc = self._sum_count(node.left)
        rs, rc = self._sum_count(node.right)
        return node.score + ls + rs, 1 + lc + rc


# Example Usage (All 7 Tasks)
bst = ExamBST()
scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

# Task 1: Insert all scores
for s in scores:
    bst.insert(s)

# Task 2: Ascending order
bst.display_ascending()

# Task 3: Highest and lowest
bst.find_highest_lowest()

# Task 4: Count above 50
bst.count_above_50()

# Task 5: Search a score
bst.search(73)
bst.search(50)

# Task 6: Delete node 67
bst.delete(67)
print("After deleting 67:")
bst.display_ascending()

# Task 7: Average of all remaining scores
bst.find_average()
