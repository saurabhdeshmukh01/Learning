class Book:
    def __init__(self, isbn, title, shelf):
        self.isbn = isbn
        self.title = title
        self.shelf = shelf


# 1. Library Book Lookup (Sorted by ISBN)
def find_book(books, target_isbn):
    low = 0
    high = len(books) - 1

    while low <= high:
        mid = (low + high) // 2

        if books[mid].isbn == target_isbn:
            return books[mid]
        elif target_isbn < books[mid].isbn:
            high = mid - 1
        else:
            low = mid + 1

    return None


# 2. First Bad Build Finder (like git bisect)
def find_first_bug(builds):
    low = 0
    high = len(builds) - 1
    first_bad = -1

    while low <= high:
        mid = (low + high) // 2

        if builds[mid] == "BAD":
            first_bad = mid
            high = mid - 1  # Check earlier builds to find where it started
        else:
            low = mid + 1

    return first_bad


# Sorted by ISBN
library = [
    Book(978013, "Clean Code", "A1"),
    Book(978020, "Design Patterns", "A3"),
    Book(978026, "CLRS Algorithms", "B2"),
    Book(978059, "Fluent Python", "C1"),
    Book(978149, "Designing Data-Intensive Apps", "C4")
]

res = find_book(library, 978026)
if res:
    print(f"Book Found: {res.title} (Shelf {res.shelf})")
else:
    print("Book not in catalog")

print()

# Build history: "OK" -> working build, "BAD" -> build with bug
builds = ["OK", "OK", "OK", "BAD", "BAD", "BAD", "BAD"]
bad_idx = find_first_bug(builds)

if bad_idx != -1:
    print(f"Bug first appeared in build v{bad_idx + 1}")
else:
    print("All builds are clean")