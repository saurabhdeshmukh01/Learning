class SongNode:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.prev = None
        self.next = None


class Playlist:
    def __init__(self):
        self.head = None
        self.curr = None

    def add_song(self, title, artist):
        new_song = SongNode(title, artist)
        if self.head is None:
            new_song.next = new_song
            new_song.prev = new_song
            self.head = new_song
            self.curr = new_song
        else:
            tail = self.head.prev
            tail.next = new_song
            new_song.prev = tail
            new_song.next = self.head
            self.head.prev = new_song
        print("Added:", title)

    def next_song(self):
        if self.curr is None:
            print("Playlist empty")
            return
        self.curr = self.curr.next
        print(f"Playing -> {self.curr.title} ({self.curr.artist})")

    def prev_song(self):
        if self.curr is None:
            print("Playlist empty")
            return
        self.curr = self.curr.prev
        print(f"Playing <- {self.curr.title} ({self.curr.artist})")

    def remove_curr(self):
        if self.curr is None:
            print("Nothing to remove")
            return

        removed = self.curr

        # Only one song in playlist
        if self.curr.next == self.curr:
            self.head = None
            self.curr = None
        else:
            self.curr.prev.next = self.curr.next
            self.curr.next.prev = self.curr.prev
            if self.curr == self.head:
                self.head = self.curr.next
            self.curr = self.curr.next

        print("Removed:", removed.title)

    def show_playlist(self):
        if self.head is None:
            print("Playlist is empty")
            return

        temp = self.head
        while True:
            mark = " *" if temp == self.curr else ""
            print(f"[{temp.title}{mark}]", end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(loops back)")


pl = Playlist()

pl.add_song("Blinding Lights", "The Weeknd")
pl.add_song("Starboy", "The Weeknd")
pl.add_song("Levitating", "Dua Lipa")

print("\nPlaylist:")
pl.show_playlist()

print()
pl.next_song()
pl.next_song()
pl.next_song()  # Loops back to first song
pl.prev_song()  # Loops back to last song

print()
pl.remove_curr()
pl.show_playlist()
