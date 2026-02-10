#45. A library stores books as a dic􀆟onary (book → copies). Find the book with maximum copies.

books = {'Book A': 5, 'Book B': 12, 'Book C': 7, 'Book D': 3}
max_copies_book = max(books, key=books.get)
print(f"The book with maximum copies is '{max_copies_book}' with {books[max_copies_book]} copies.")
