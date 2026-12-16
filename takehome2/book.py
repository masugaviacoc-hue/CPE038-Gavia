class Book:
    def __init__(self, title, copies):
        self.title = title
        self.copies = copies

    def borrow(self):
        if self.copies > 0:
            self.copies -= 1
            return True
        return False


if __name__ == "__main__":
    book = Book("Think Python", 2)
    print(book.title, "initial copies:", book.copies)
    print("Borrow 1:", book.borrow(), "| copies left:", book.copies)
    print("Borrow 2:", book.borrow(), "| copies left:", book.copies)
    print("Borrow 3:", book.borrow(), "| copies left:", book.copies)
