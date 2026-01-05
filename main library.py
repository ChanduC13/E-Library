class ELibrary:

    def __init__(s):

        s.books=[]

        # Adding method used to add a new book

        def add(s,t,a):
            s.books.append({"title":t,"author":a,"status":"Available"})

            print("\nBook added\n")


    # Viewing method used to see all books

    def view(s):

        if not s.books:

            print("\nNo books yet!\n");return
        
        print("\n--- Book List ---")

        for i,b in enumerate(s.books,1):

            print(f"{i}. {b['title']} by {b['author']} - {b['status']}")

        print()

    # Borrowing method used to borrow a book

    def borrow(s,i):

        if 0<i<=len(s.books):

            if s.books[i-1]['status']=="Available":

                s.books[i-1]['status']="Borrowed"

                print("\nBook borrowed!\n")

            else:print("\nNot available!\n")

    # Returning method used to return a borrowed book

    def ret(s,i):

        if 0<i<=len(s.books):

            if s.books[i-1]['status']=="Borrowed":

                s.books[i-1]['status']="Available"

                print("\nBook returned!\n")

            else:print("\nInvalid return!\n")

    # Searching method used to search books by title or author

    def search(s,k):

        print("\n--- Search Results ---")

        f=False

        for b in s.books:

            if k.lower() in b['title'].lower() or k.lower() in b['author'].lower():

                print(f"{b['title']} by {b['author']} - {b['status']}")

                f=True

        if not f: print("No match found")

        print()

    # Removing method used to remove a book from library

    def rem(s,i):

        if 0<i<len(s.books):

            print("\nRemoved:",s.books[i-1]['title'],"\n")

            s.books.pop(i-1)

        # Statistics method used to show library stats

        def stats(s):
             
             t=len(s.books)

             br=sum(b['status']=="Borrowed" for b in s.books)

             print(f"\nTotal:{t} | Borrowed:{br} | Available:{t-br}\n")


lib=ELibrary()

while True:

    print("=== E-library Menu ===")

    print("1.Add     Add new book")

    print("2.View    View all books")

    print("3.Borrow  Borrow a book")

    print("4.Return   Return a book")

    print("5.Search   Search a book")

    print("6.Remove   Remove a book")

    print("7.Stats    Show library stats")

    print("8.Exit     Quit program\n")

    c=input("Choose: ")

    if c=="1":lib.add(input("Title:"),input("Author:"))

    elif c=="2":lib.view()

    elif c=="3":lib.borrow(int(input("Book No:")))

    elif c=="4":lib.ret(int(input("Book No:")))

    elif c=="5":lib.search(input("Keyword:"))

    elif c=="6":lib.rem(int(input("Book No:")))

    elif c=="7":lib.stats()

    elif c=="8":break


    