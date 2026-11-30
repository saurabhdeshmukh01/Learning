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