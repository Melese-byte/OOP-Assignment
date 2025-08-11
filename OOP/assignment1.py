# Assignment 1: Design Your Own Class!

class Book:
  def __init__(self, title, author, pages):
    self.title = title
    self.author = author
    self.pages = pages

  def read(self):
    print(f"Reading '{self.title}' by {self.author}.")

  def info(self):
    print(f"'{self.title}' by {self.author}, {self.pages} pages.")

# Inheritance layer: EBook inherits from Book
class EBook(Book):
  def __init__(self, title, author, pages, file_size):
    super().__init__(title, author, pages)
    self.file_size = file_size  # in MB

  def download(self):
    print(f"Downloading '{self.title}' ({self.file_size}MB)...")

  # Polymorphism: override info()
  def info(self):
    print(f"'{self.title}' (E-Book) by {self.author}, {self.pages} pages, {self.file_size}MB.")

# Activity 2: Polymorphism Challenge!

class Vehicle:
  def move(self):
    print("Vehicle is moving.")

class Car(Vehicle):
  def move(self):
    print("Driving 🚗")

class Plane(Vehicle):
  def move(self):
    print("Flying ✈️")

class Bicycle(Vehicle):
  def move(self):
    print("Pedaling 🚴")

# Example usage:
if __name__ == "__main__":
  # Assignment 1 demo
  book = Book("1984", "George Orwell", 328)
  ebook = EBook("Digital Fortress", "Dan Brown", 356, 2)
  book.read()
  book.info()
  ebook.read()
  ebook.download()
  ebook.info()

  # Activity 2 demo
  vehicles = [Car(), Plane(), Bicycle()]
  for v in vehicles:
    v.move()