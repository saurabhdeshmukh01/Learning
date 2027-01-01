class ProductNode:
    def __init__(self, product_id, product_name, price):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.left = None
        self.right = None


class EcommerceCatalogBST:
    def __init__(self):
        self.root = None

    # 1. Insert product sorted by price
    def insert(self, product_id, product_name, price):
        self.root = self._insert(self.root, product_id, product_name, price)

    def _insert(self, node, product_id, product_name, price):
        if node is None:
            return ProductNode(product_id, product_name, price)

        if price < node.price:
            node.left = self._insert(node.left, product_id, product_name, price)
        else:
            node.right = self._insert(node.right, product_id, product_name, price)
        return node

    # 2. Display all products sorted from lowest to highest price (Inorder Traversal)
    def display_sorted_by_price(self):
        if self.root is None:
            print("Catalog is empty.")
            return
        print("Products (Lowest to Highest Price):")
        self._inorder(self.root)

    def _inorder(self, node):
        if node is not None:
            self._inorder(node.left)
            print(f"  Rs.{node.price} - {node.product_name} (ID: {node.product_id})")
            self._inorder(node.right)

    # 3. Search for a product by exact price
    def search_by_price(self, target_price):
        found_node = self._search(self.root, target_price)
        if found_node:
            print(f"Found at Rs.{target_price}: {found_node.product_name} (ID: {found_node.product_id})")
        else:
            print(f"No product found at Rs.{target_price}")
        return found_node

    def _search(self, node, target_price):
        if node is None:
            return None
        if target_price == node.price:
            return node
        if target_price < node.price:
            return self._search(node.left, target_price)
        return self._search(node.right, target_price)

    # 4. Find cheapest and most expensive product
    def find_price_extremes(self):
        if self.root is None:
            print("Catalog is empty.")
            return

        cheapest = self.root
        while cheapest.left is not None:
            cheapest = cheapest.left

        expensive = self.root
        while expensive.right is not None:
            expensive = expensive.right

        print(f"Cheapest: {cheapest.product_name} (Rs.{cheapest.price})")
        print(f"Most Expensive: {expensive.product_name} (Rs.{expensive.price})")

    # 5. Count products within a budget (price <= max_budget)
    def count_within_budget(self, max_budget):
        total = self._count_budget(self.root, max_budget)
        print(f"Products under Rs.{max_budget}: {total}")
        return total

    def _count_budget(self, node, max_budget):
        if node is None:
            return 0

        if node.price <= max_budget:
            return (
                1
                + self._count_budget(node.left, max_budget)
                + self._count_budget(node.right, max_budget)
            )
        else:
            # Skip right subtree since all prices there are even higher
            return self._count_budget(node.left, max_budget)


if __name__ == "__main__":
    catalog = EcommerceCatalogBST()

    catalog.insert("P01", "Wireless Mouse", 799)
    catalog.insert("P02", "USB-C Cable", 299)
    catalog.insert("P03", "Mechanical Keyboard", 2499)
    catalog.insert("P04", "Laptop Stand", 599)
    catalog.insert("P05", "Noise-Canceling Headphones", 4999)
    catalog.insert("P06", "Webcam HD", 1499)

    catalog.display_sorted_by_price()
    print()

    catalog.find_price_extremes()
    print()

    catalog.search_by_price(1499)
    catalog.search_by_price(999)
    print()

    catalog.count_within_budget(1500)