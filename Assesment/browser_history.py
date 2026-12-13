class PageNode:
    def __init__(self, url):
        self.url = url
        self.prev = None
        self.next = None


class BrowserHistory:
    def __init__(self, home_url):
        self.curr = PageNode(home_url)
        print("Opened:", self.curr.url)

    def visit(self, url):
        new_page = PageNode(url)
        # Visiting a new link drops forward history
        self.curr.next = new_page
        new_page.prev = self.curr
        self.curr = new_page
        print("Visited ->", self.curr.url)

    def back(self, steps=1):
        while steps > 0 and self.curr.prev is not None:
            self.curr = self.curr.prev
            steps -= 1
        print("Back    ->", self.curr.url)
        return self.curr.url

    def forward(self, steps=1):
        while steps > 0 and self.curr.next is not None:
            self.curr = self.curr.next
            steps -= 1
        print("Forward ->", self.curr.url)
        return self.curr.url


bh = BrowserHistory("google.com")

bh.visit("github.com")
bh.visit("stackoverflow.com")
bh.visit("leetcode.com")

print()
bh.back(1)
bh.back(1)
bh.forward(1)

print()
bh.visit("youtube.com")
bh.forward(1)
bh.back(2)