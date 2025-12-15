import os 

class Library:
    def categories(self, folder):
        categories = [category for category in os.listdir(folder)
                      if os.path.isdir(os.path.join(folder, category))]
        return categories
    
    def books(self, category_folder):
        books = [book for book in sorted(os.listdir(category_folder))]
        dict_books = {}
        for i in range(len(books)):
            dict_books[i + 1] = books[i]
            i += 1
        return dict_books