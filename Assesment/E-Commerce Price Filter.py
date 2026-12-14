class Item:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price


# 1. Exact Product ID Lookup (Sorted by pid)
def find_by_id(items, target_id):
    low = 0
    high = len(items) - 1

    while low <= high:
        mid = (low + high) // 2

        if items[mid].pid == target_id:
            return items[mid]
        elif target_id < items[mid].pid:
            high = mid - 1
        else:
            low = mid + 1

    return None


# 2. First item >= min_price (Sorted by price - Lower Bound Binary Search)
def filter_from_price(items, min_price):
    low = 0
    high = len(items) - 1
    ans_idx = -1

    while low <= high:
        mid = (low + high) // 2

        if items[mid].price >= min_price:
            ans_idx = mid
            high = mid - 1  # Keep looking left for an even cheaper match
        else:
            low = mid + 1

    return ans_idx


# Sorted by Product ID
catalog = [
    Item(102, "USB Cable", 299),
    Item(108, "Laptop Stand", 599),
    Item(115, "Wireless Mouse", 799),
    Item(124, "HD Webcam", 1499),
    Item(139, "Mechanical Keyboard", 2499),
    Item(150, "ANC Headphones", 4999)
]

# Test 1: Search by ID
item = find_by_id(catalog, 124)
if item:
    print(f"Found ID {item.pid}: {item.name} - Rs.{item.price}")
else:
    print("Product ID not found")

print()

# Test 2: Price filter (show all items >= Rs.1000)
budget = 1000
start_idx = filter_from_price(catalog, budget)

if start_idx != -1:
    print(f"Products starting from Rs.{budget}:")
    for i in range(start_idx, len(catalog)):
        print(f"  {catalog[i].name} (Rs.{catalog[i].price})")
else:
    print("No products in this price range")