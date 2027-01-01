# Q4. Generate 4 random salaries between 20000 and 50000 (use seed 7 for repeatable
# output). Compute 10% tax rounded up with math.ceil, find the highest salary, pick a
# random employee name and print the square root of the total salary. (5 marks)
# import random
# import math

random.seed(7)
sal = [random.randint(20000,50000) for i in range(4)]
print (sal)
tax = [math.ceil(s * 0.1) for s in sal]
print(tax)
print(max(sal))
print((random.choice(["A","B","C"])))
sqr = round(math.sqrt(sum(sal)),2)
print(sqr)

# Q5. Define a custom exception InvalidSalaryError. Write set_salary() that raises it for
# salaries below 10000 and handle it with try, except and finally. (5 marks)



class InvalidSalaryError(Exception):
    pass

def set_sal(sal):
    if sal < 10000:
        raise InvalidSalaryError("Salary must be greater than 10000")
    return sal

for i in (31112,32234,535):
    try:
        set_sal(i)
        print(f"Set salary{i}")
    except InvalidSalaryError as e:
        print(f"for salary {i} is {e}")
    finally:
        print("Executed")


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Overload + (addition)
    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    # Overload - (subtraction)
    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    # Overload * (scalar multiplication)
    def __mul__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector(self.x * scalar, self.y * scalar)

    # Overload == (equality)
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    # String representation for print()
    def __str__(self):
        return f"Vector({self.x}, {self.y})"


# Usage
v1 = Vector(2, 3)
v2 = Vector(4, 1)

print(v1 + v2)   # Output: Vector(6, 4)
print(v1 - v2)   # Output: Vector(-2, 2)
print(v1 * 3)    # Output: Vector(6, 9)
print(v1 == v2)  # Output: False