class StudentNode:
    def __init__(self, roll, name, cgpa):
        self.roll = roll
        self.name = name
        self.cgpa = cgpa
        self.left = None
        self.right = None
        self.height = 1


class StudentIndexAVL:
    def h(self, node):
        return node.height if node else 0

    def bf(self, node):
        return self.h(node.left) - self.h(node.right) if node else 0

    def right_rot(self, y):
        x = y.left
        t2 = x.right
        x.right = y
        y.left = t2
        y.height = 1 + max(self.h(y.left), self.h(y.right))
        x.height = 1 + max(self.h(x.left), self.h(x.right))
        return x

    def left_rot(self, x):
        y = x.right
        t2 = y.left
        y.left = x
        x.right = t2
        x.height = 1 + max(self.h(x.left), self.h(x.right))
        y.height = 1 + max(self.h(y.left), self.h(y.right))
        return y

    def add_student(self, root, roll, name, cgpa):
        if root is None:
            return StudentNode(roll, name, cgpa)
        if roll < root.roll:
            root.left = self.add_student(root.left, roll, name, cgpa)
        elif roll > root.roll:
            root.right = self.add_student(root.right, roll, name, cgpa)
        else:
            return root

        root.height = 1 + max(self.h(root.left), self.h(root.right))
        bal = self.bf(root)

        if bal > 1 and roll < root.left.roll:
            return self.right_rot(root)
        if bal < -1 and roll > root.right.roll:
            return self.left_rot(root)
        if bal > 1 and roll > root.left.roll:
            root.left = self.left_rot(root.left)
            return self.right_rot(root)
        if bal < -1 and roll < root.right.roll:
            root.right = self.right_rot(root.right)
            return self.left_rot(root)

        return root

    def find_student(self, root, roll):
        if root is None:
            return None
        if roll == root.roll:
            return root
        if roll < root.roll:
            return self.find_student(root.left, roll)
        return self.find_student(root.right, roll)


db = StudentIndexAVL()
root = None

# Sequential admissions
root = db.add_student(root, 101, "Rohan", 8.2)
root = db.add_student(root, 102, "Sneha", 9.1)
root = db.add_student(root, 103, "Amit", 7.8)
root = db.add_student(root, 104, "Priya", 8.7)
root = db.add_student(root, 105, "Vikram", 8.0)

print("Root after sequential inserts:", root.roll, root.name)
print("Tree height:", root.height)

st = db.find_student(root, 104)
if st:
    print(f"Found -> Roll {st.roll}: {st.name} (CGPA: {st.cgpa})")
