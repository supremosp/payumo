class Book_skgp:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def display_book_skgp(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)
        print()

book1_skgp = Book_skgp("Python Programming", "John Smith", 2022)
book2_skgp = Book_skgp("Data Science Basics", "Jane Doe", 2021)
book3_skgp = Book_skgp("Web Development", "Mike Johnson", 2023)

book1_skgp.display_book_skgp()
book2_skgp.display_book_skgp()
book3_skgp.display_book_skgp()
