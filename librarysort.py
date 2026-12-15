books = ["The Naturals", "The Inheritance Games", "A Good Girl's Guide To Murder", "5 Survive"].
print("Books:", len(books), books)
print("First:", books[0], "| Last:", books[-1])        
shelves = ["C1", "H2", "M1", "W3"]
shelf_of = {}  
print("Shelf map:", shelf_of)
def where_is(book):
    """Return the shelf code, or a message if the library does not have the book."""
    return "?" 


for title in ["5 Survive", "Six of Crows"]:                               
    print(title, "->", where_is(title))

librarian = {"name": "Mr Wii", "desk": "Front"}             
