"""
this module implements a bookstore ordering system, including data models for customers, books, orders, shipping, and invoices, 
as well as a graphical user interface (gui) built using the tkinter library.

classes:
    customer: represents a customer with a name, phone number, and email.
    stock: represents a book in the store, including title, author, and price.
    order: represents an order placed by a customer for a specific book.
    shipping: handles shipping details, including shipping date, cost calculation, and tracking urgent shipments.
    invoice: manages invoices, including invoice number, order details, and total cost calculations.
    bookstore: a backend representation of the bookstore, handling invoices and search functionality.
    test: a utility class for testing the functionality of the system.
    bookorderingsystem: a gui-based application for managing the bookstore, including adding customers, books, placing orders, 
                        and viewing invoices.

functions:
    bookorderingsystem.setup_main_menu: sets up the main menu of the gui with navigation buttons.
    bookorderingsystem.run_test: runs predefined test cases using the test class.
    bookorderingsystem.add_customer_nav: opens a window for adding customers to the system.
    bookorderingsystem.add_book_nav: opens a window for adding books to the system.
    bookorderingsystem.place_order_nav: opens a window for placing orders for books by customers.
    bookorderingsystem.view_invoices_nav: opens a window to display a list of all invoices.
    bookorderingsystem.search_invoice: opens a window for searching invoices by their number.
    bookorderingsystem.show_urgent_count: displays the total count of urgent shipments.

usage:
    run the script directly to launch the bookorderingsystem gui application. the gui provides options to add customers,
    add books, place orders, view invoices, search for invoices, and track urgent shipments.
"""



import datetime
import tkinter as tk
from tkinter import messagebox

# data classes for the bookstore
class Customer: # data classes for the bookstore
    def __init__(self, name: str, phone: str, email: str): # constructor to initialize a customer with name, phone, and email
        self._name = name
        self._phone = phone
        self._email = email

    @property # getter for name
    def name(self):
        return self._name

    @property # getter for phone

    def phone(self):
        return self._phone

    @property # getter for email
    def email(self):
        return self._email


class Stock: # constructor to initialize a book with title, author, and price
    def __init__(self, book_name: str, author: str, price: float):
        self._book_name = book_name
        self._author = author
        self._price = price

    @property
    def book_name(self):
        return self._book_name

    @property
    def author(self):
        return self._author

    @property
    def price(self):
        return self._price


class Order: # allows user to place an order
    def __init__(self, customer: Customer, book: Stock):
        self._customer = customer
        self._book = book

    @property
    def customer(self):
        return self._customer

    @property
    def book(self):
        return self._book


class Shipping:
    _count_urgent = 0  # class variable to track all urgent shipments

    def __init__(self, order: Order, ship_date: datetime.date):
        self._order = order
        self._ship_date = ship_date
        self._ship_cost = 0.0

    @property
    def ship_date(self):
        return self._ship_date

    @property
    def ship_cost(self):
        return self._ship_cost

    @classmethod # class method to return the count of urgent shipments
    def count_urgent(cls):
        return cls._count_urgent # returns the value of the class variable '_count_urgent', which keeps track of the number of urgent shipments

    def calc_ship_cost(self, is_urgent: bool): # method to calculate shipping cost based on whether the order is urgent
        if is_urgent:
            self._ship_cost = 5.45
            Shipping._count_urgent += 1
        else:
            self._ship_cost = 3.95
        return self._ship_cost



class Invoice:  # constructor to initialize an invoice with invoice number, stock, and shipping order
    def __init__(self, invoice_nbr: str, stock: Stock, ship_order: Shipping):
        self._invoice_nbr = invoice_nbr
        self._stock = stock
        self._ship_order = ship_order
        self._total_cost = 0.0

    @property # getter for invoice number
    def invoice_nbr(self):
        return self._invoice_nbr

    def invoice(self): # method to calculate the total cost of the invoice (book price + shipping cost)
        self._total_cost = self._stock.price + self._ship_order.ship_cost
        return self._total_cost


class BookStore: # constructor to initialize the bookstore with an empty list of invoices
    def __init__(self):
        self.invoices = []
        self.message = "Invoice not found"

    @property # getter for invoices
    def get_invoices(self):
        return self.invoices

    def search_invoice(self, nbr):
        for invoice in self.invoices:
            if invoice.invoice_nbr == nbr:
                return invoice
        print(self.message)
        return None


class Test:
    @staticmethod
    def main():
        customer1 = Customer("Maya", "72164238", "maya.123@gmail.com")
        customer2 = Customer("John", "89327325", "john.123@gmail.com")
        customer3 = Customer("Nina", "834098234", "nina.123@gmail.com")

        stock1 = Stock("Book_name1", "Author_1", 32.89)
        stock2 = Stock("Book_name2", "Author_2", 63.09)
        stock3 = Stock("Book_name3", "Author_3", 22.98)

        order1 = Order(customer1, stock1)
        order2 = Order(customer2, stock2)
        order3 = Order(customer3, stock3)

        shipping1 = Shipping(order1, datetime.date.today())
        shipping2 = Shipping(order2, datetime.date.today())
        shipping3 = Shipping(order3, datetime.date.today())

        shipping1.calc_ship_cost(True)
        shipping2.calc_ship_cost(False)
        shipping3.calc_ship_cost(True)

        invoice1 = Invoice("INV001", stock1, shipping1)
        invoice2 = Invoice("INV002", stock2, shipping2)
        invoice3 = Invoice("INV003", stock3, shipping3)

        bookstore = BookStore()
        bookstore.invoices.extend([invoice1, invoice2, invoice3])

        print(f"Number of urgent shipments: {Shipping.count_urgent()}")
        print(f"Invoice 1 total cost: {invoice1.invoice():.2f}")
        print(f"Invoice 2 total cost: {invoice2.invoice():.2f}")
        print(f"Invoice 3 total cost: {invoice3.invoice():.2f}")

        bookstore.search_invoice("INV0004")



class BookOrderingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Ordering System")
        self.root.geometry('800x600')
        self.root.configure(bg='#84738C')

        self.customers = []  # list of customer objects
        self.books = []  # list of stock objects
        self.invoices = []  # list of invoices
        self.invoice_counter = 1  # counter for invoice numbers

        self.setup_main_menu()

    def setup_main_menu(self):
        frame = tk.Frame(self.root, bg='#84738C')
        frame.pack(expand=True, fill='both')

        tk.Label(frame, text="Main Menu", bg='#84738C', font=("Arial", 20)).pack(pady=20)

        tk.Button(frame, text="Add Customer", command=self.add_customer_nav, width=20, font=("Arial", 12)).pack(pady=10)
        tk.Button(frame, text="Add Book", command=self.add_book_nav, width=20, font=("Arial", 12)).pack(pady=10)
        tk.Button(frame, text="Place Order", command=self.place_order_nav, width=20, font=("Arial", 12)).pack(pady=10)
        tk.Button(frame, text="View Invoices", command=self.view_invoices_nav, width=20, font=("Arial", 12)).pack(pady=10)
        tk.Button(frame, text="Search", command=self.search_invoice, width=20, font=("Arial", 12)).pack(pady=10)
        tk.Button(frame, text="Show Urgent Count", command=self.show_urgent_count, width=20, font=("Arial", 12)).pack(pady=10)
        tk.Button(frame, text="Run Test", command=self.run_test, width=20, font=("Arial", 12)).pack(pady=10)
        tk.Button(frame, text="Exit", command=self.root.quit, width=20, font=("Arial", 12)).pack(pady=10)

    def run_test(self):
    # call the Test.main() function to run the tests
        Test.main()



    
    def show_urgent_count(self): # function to show total number of urgent shipments
        urgent_count = Shipping.count_urgent()
        messagebox.showinfo("Urgent Shipments", f"Total number of urgent shipments: {urgent_count}")

    
    def add_customer_nav(self): # customer button navigation
        customer_window = tk.Toplevel(self.root)
        customer_window.title("Add Customer")
        customer_window.geometry('500x500')
        customer_window.configure(bg="#84738C")

        tk.Label(customer_window, text="Add Customer", bg="#84738C", font=("Arial", 16)).pack(pady=10)
        #styling
        tk.Label(customer_window, text="Name:", bg="#84738C").pack()
        name_entry = tk.Entry(customer_window)
        name_entry.pack()

        tk.Label(customer_window, text="Phone:", bg="#84738C").pack()
        phone_entry = tk.Entry(customer_window)
        phone_entry.pack()

        tk.Label(customer_window, text="Email:", bg="#84738C").pack()
        email_entry = tk.Entry(customer_window)
        email_entry.pack()

        def submit_customer():
            name = name_entry.get().strip()
            phone = phone_entry.get().strip()
            email = email_entry.get().strip()

            if name and phone and email:
                try:
                    phone = int(phone)
                    new_customer = Customer(name, phone, email)  # using the customer class
                    self.customers.append(new_customer)
                    messagebox.showinfo("Success", "Customer added successfully!")
                    self.update_customer_list()
                except ValueError:
                    messagebox.showwarning("Input Error", "Phone must be a valid number.")
            else:
                messagebox.showwarning("Input Error", "Please fill in all fields.")

        tk.Button(customer_window, text="Submit", command=submit_customer).pack(pady=10)

        tk.Label(customer_window, text="Customer List", bg="#ADD8E6", font=("Arial", 14)).pack(pady=10)

        customer_list = tk.Text(customer_window, width=50, height=15)
        customer_list.pack(pady=10)

        def update_customer_list():
            customer_list.delete(1.0, tk.END)
            for customer in self.customers:
                customer_list.insert(tk.END, f"Name: {customer.name}, Phone: {customer.phone}, Email: {customer.email}\n")

    def add_book_nav(self): # book button navigation
        book_window = tk.Toplevel(self.root)
        book_window.title("Add Book")
        book_window.geometry('500x500')
        book_window.configure(bg="#84738C")

        tk.Label(book_window, text="Add Book", bg="#84738C", font=("Arial", 16)).pack(pady=10)

        tk.Label(book_window, text="Title:", bg="#84738C").pack()
        title_entry = tk.Entry(book_window)
        title_entry.pack()
        #styling
        tk.Label(book_window, text="Author:", bg="#84738C").pack()
        author_entry = tk.Entry(book_window)
        author_entry.pack()

        tk.Label(book_window, text="Price:", bg="#84738C").pack()
        price_entry = tk.Entry(book_window)
        price_entry.pack()

        def submit_book():
            title = title_entry.get().strip()
            author = author_entry.get().strip()
            price = price_entry.get().strip()

            if title and author and price:
                try:
                    price = float(price)
                    new_book = Stock(title, author, price)  # using the stock class
                    self.books.append(new_book)
                    messagebox.showinfo("Success", "Book added successfully!")
                    self.update_book_list()
                except ValueError:
                    messagebox.showwarning("Input Error", "Price must be a valid number.") #error handling
            else:
                messagebox.showwarning("Input Error", "Please fill in all fields.")

        tk.Button(book_window, text="Submit", command=submit_book).pack(pady=10)

        tk.Label(book_window, text="Book List", bg="#ADD8E6", font=("Arial", 14)).pack(pady=10)

        book_list = tk.Text(book_window, width=50, height=15)
        book_list.pack(pady=10)

    def update_book_list(self):
        book_list = tk.Text(self.book_window, width=50, height=15)
        book_list.pack(pady=10)
    
    # clear the existing text
        book_list.delete(1.0, tk.END)

    # insert new book data into the text widget
        for book in self.books:
            book_list.insert(tk.END, f"Title: {book.book_name}, Author: {book.author}, Price: ${book.price:.2f}\n")


    def find_customer_by_name(self, name):
        for customer in self.customers:
            if customer.name == name:
                return customer
        return None

    def find_book_by_title(self, title):
        for book in self.books:
            if book.book_name == title:
                return book
        return None

    def place_order_nav(self):
        order_window = tk.Toplevel(self.root)
        order_window.title("Place Order")
        order_window.geometry("500x400")
        order_window.configure(bg="#84738C")

        tk.Label(order_window, text="Place Order", font=("Arial", 16), bg="#84738C").pack(pady=10)

        # dropdown for selecting customer
        tk.Label(order_window, text="Select Customer:", bg="#84738C").pack()
        customer_var = tk.StringVar(order_window)
        customer_var.set("Select a customer")  # Default value
        customer_menu = tk.OptionMenu(order_window, customer_var, *[c.name for c in self.customers])
        customer_menu.pack(pady=5)

        # dropdown for selecting book
        tk.Label(order_window, text="Select Book:", bg="#84738C").pack()
        book_var = tk.StringVar(order_window)
        book_var.set("Select a book")  # Default value
        book_menu = tk.OptionMenu(order_window, book_var, *[b.book_name for b in self.books])
        book_menu.pack(pady=5)

        # urgent checkbox
        urgent_var = tk.BooleanVar()
        tk.Checkbutton(order_window, text="Urgent Order", variable=urgent_var, bg="#84738C").pack(pady=5)

        def place_order():
            customer_name = customer_var.get()
            book_title = book_var.get()
            is_urgent = urgent_var.get()

            if customer_name == "Select a customer" or book_title == "Select a book":
                messagebox.showwarning("Input Error", "Please select both a customer and a book.")
                return

            customer = self.find_customer_by_name(customer_name)
            book = self.find_book_by_title(book_title)

            if customer and book:
                shipping_cost = 5.45 if is_urgent else 3.95
                total_cost = book.price + shipping_cost
                invoice_number = f"INV{self.invoice_counter:03}"
                self.invoice_counter += 1

                self.invoices.append((invoice_number, customer, book, total_cost))

                messagebox.showinfo(
                    "Order Placed",
                    f"Order for '{book.book_name}' by {customer.name} placed successfully!\n"
                    f"Invoice Number: {invoice_number}\nTotal Cost: ${total_cost:.2f}"
                )
            else:
                messagebox.showerror("Error", "Invalid customer or book selection.")

        tk.Button(order_window, text="Place Order", command=place_order).pack(pady=10)

    def view_invoices_nav(self):
        view_window = tk.Toplevel(self.root)
        view_window.title("View Invoices")
        view_window.geometry("500x400")
        view_window.configure(bg="#84738C")

        tk.Label(view_window, text="Invoice List", font=("Arial", 16), bg="#84738C").pack(pady=10)

        invoice_display = tk.Text(view_window, width=60, height=15)
        invoice_display.pack(pady=10)

        for invoice_number, customer, book, total_cost in self.invoices:
            invoice_display.insert(
                tk.END,
                f"Invoice: {invoice_number}, Customer: {customer.name}, Book: {book.book_name}, Total: ${total_cost:.2f}\n")

    def search_invoice(self):
        search_window = tk.Toplevel(self.root)
        search_window.title("Search Invoice")
        search_window.geometry("400x200")
        search_window.configure(bg="#84738C")

        tk.Label(search_window, text="Search Invoice", font=("Arial", 16), bg="#84738C").pack(pady=10)

        tk.Label(search_window, text="Enter Invoice Number:", bg="#84738C").pack()
        invoice_entry = tk.Entry(search_window)
        invoice_entry.pack(pady=5)

        def perform_search():
            invoice_number = invoice_entry.get().strip()
            if not invoice_number:
                messagebox.showwarning("Input Error", "Please enter an invoice number.")
                return

            # check if the invoice exists
            invoice_found = any(invoice_number == invoice[0] for invoice in self.invoices)
            if invoice_found:
                messagebox.showinfo("Invoice Found", f"Invoice '{invoice_number}' exists in the system.")
            else:
                messagebox.showerror("Invoice Not Found", f"Invoice '{invoice_number}' does not exist in the system.")

        # add a button to perform the search
        tk.Button(search_window, text="Search", command=perform_search).pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = BookOrderingSystem(root)
    root.mainloop()