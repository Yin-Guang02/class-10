class Library:
    def __init__(self,list,name):
        self.booklist = list
        self.name = name
        self.lendDict = {}
    def displayBooks(self):
        print(f"we have following books in our library:{self.name}")
        for book in self.booklist:
            print(book)
    def lendBook(self,user,book):
        if book not in self.lendDict.keys():
            self.lendDict.update({book:user})
            print("lender-book database has been updated. you can take the book now")
        else:
            print(f"book is aldready being used by {self.lendDict[book]}")
    def addBook(self,book):
        self.booklist.append(book)
        print("Book has been added to the book list")
    def returnBook(self,book):
        self.lendDict.pop(book)
if __name__ == '__main__':
    books = Library(['Python','Rich dad Poor Dad','Harry Potterr','C++ basics','algorithms by CLRS'],"Let's Upskill")
    while(True):
        print(f"welcome to the {books.name} library. Enter your choice to continue")
        print("1. Display Books")
        print("2. Lend a Book")
        print("3. Add a Book")
        print("4. Return a Book")
        user_choice = input()
        if user_choice not in ['1','2','3','4']:
            print("please enter a valid option")
            continue
        else:
            user_choice = int(user_choice)
        if user_choice == 1:
            books.displayBooks()
        elif user_choice == 2:
            book = input("enter the name of the book you want to lend:")
            user = input("enter your name:")
            books.lendBook(user, book)
        elif user_choice == 3:
            book = input("enter the name of the book you want to add:")
            books.addBook(book)
        elif user_choice == 4:
            book = input("enter the name of the book you want to return:")
            books.returnBook(book)
        else:
            print("not a valid option")
        print("press q to quit and c to continue")
        user_choice2 = ""
        while(user_choice2!="c" and user_choice2!="q"):
            user_choice2 = input()
            if user_choice2 == "q":
                exit()
            elif user_choice2 == "c":
                continue