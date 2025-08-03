books = {
    "book_1":{
        'title': 'Python Programming',
        'author': 'John Doe',
        'year': 2020,
        'price': 29.99545
    },
    "book_2" :{
        'title':'Data Science with Python',
        'author':'Jane Smith',
        'year':2021,
        'price': 34.99
    }


}


add_book = input("Do you want to add a new book? (yes/no): ").strip().lower()
if add_book == 'yes':
    book_name = input("Enter the book name (e.g., book_3): ").strip()
    title = input("Enter the book title: ").strip()
    author = input("Enter the author's name: ").strip()
    year = int(input("Enter the publication year: ").strip())
    price = float(input("Enter the book price: ").strip())
    books[book_name] = {
        'title': title,
        'author': author,
        'year':year,
        'price':price
    }
elif add_book == 'no':
    print("No new book added.")
else:
    print("Invalid input. Please enter 'yes' or 'no'.")

# Displaying the books in the library
print("\nBooks in the library:")
for book_key,book_info in books.items():
    print(f"{book_key}:{book_info['title']} by {book_info['author']} ({book_info['year']}) - ${book_info['price']:.2f}")
    
# user = input("Enter the book name (e.g., book_1, book_2): ")


# if user in books:
#     book = books[user]
#     print(f"Title: {book['title']}")
#     print(f"Author: {book['author']}")
#     print(f"Year: {book['year']}")
#     print(f"Price: ${book['price']:.2f}")

# else:
#         print("Book not found in the library.")
