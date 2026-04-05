# Application starting 
from tkinter import *
from tkinter import messagebox

# ---------------- GLOBAL VARIABLES ----------------
hire_details = []   # Stores all records
total_entries = 0   # Counts total number of entries


# ---------------- FUNCTIONS ----------------

# Quit application
def quit_app():
    main_window.destroy()


# ---------------- ADD ENTRY ----------------
def append_name():
    global hire_details, total_entries

    # Get all user inputs from the entry boxes
    name = entry_full_name.get()
    receipt = entry_receipt_number.get()
    item = entry_items_hired.get()
    quantity = entry_number_hired.get()
    date_hired = entry_date_hired.get()
    return_date = entry_date_return.get()

    # Validate the input data before adding it to the list
    if not check_input(name, receipt, item, quantity, return_date):
        return

    # Store the data as a list inside the main hire_details list
    hire_details.append([name, receipt, item, quantity, date_hired, return_date])

    # Increase total number of entries
    total_entries += 1

    # Clear all input fields for next entry
    entry_full_name.delete(0, END)
    entry_receipt_number.delete(0, END)
    entry_items_hired.delete(0, END)
    entry_number_hired.delete(0, END)
    entry_date_hired.delete(0, END)
    entry_date_return.delete(0, END)


# ---------------- PRINT TABLE ----------------
def entry_print():
    refresh_table()


# ---------------- CLEAR INPUTS ----------------
def clear_fields():
    entry_full_name.delete(0, END)
    entry_receipt_number.delete(0, END)
    entry_items_hired.delete(0, END)
    entry_number_hired.delete(0, END)
    entry_date_hired.delete(0, END)
    entry_date_return.delete(0, END)


# ---------------- DELETE ROW ----------------
def delete_row():
    global hire_details, total_entries

    try:
        # Get row number from user
        row = int(entry_row.get())

        # Remove the selected record
        hire_details.pop(row)

        # Decrease total entries
        total_entries -= 1

        # Refresh table display
        refresh_table()

    except:
        messagebox.showerror("Error", "Invalid row number")


# ---------------- REFRESH TABLE ----------------
def refresh_table():

    # Remove old table data (prevents duplication)
    for widget in main_window.grid_slaves():
        if int(widget.grid_info()["row"]) > 8:
            widget.destroy()

    # Display updated data
    for i, data in enumerate(hire_details):

        # Display row number
        Label(main_window, text=i).grid(column=0, row=i+9)

        # Display each column value
        for j, value in enumerate(data):
            Label(main_window, text=value).grid(column=j+1, row=i+9)


# ---------------- UI SETUP ----------------
def setup_buttons():
    global entry_full_name, entry_receipt_number, entry_items_hired
    global entry_number_hired, entry_row, entry_date_hired, entry_date_return

    # Create labels and entry boxes for user input

    Label(main_window, text="Customer Name").grid(column=0, row=2)
    entry_full_name = Entry(main_window)
    entry_full_name.grid(column=2, row=2)

    Label(main_window, text="Receipt Number").grid(column=0, row=3)
    entry_receipt_number = Entry(main_window)
    entry_receipt_number.grid(column=2, row=3)

    Label(main_window, text="Items Hired").grid(column=0, row=4)
    entry_items_hired = Entry(main_window)
    entry_items_hired.grid(column=2, row=4)

    Label(main_window, text="Number Hired").grid(column=0, row=5)
    entry_number_hired = Entry(main_window)
    entry_number_hired.grid(column=2, row=5)

    Label(main_window, text="Date Hired").grid(column=0, row=6)
    entry_date_hired = Entry(main_window)
    entry_date_hired.grid(column=2, row=6)

    Label(main_window, text="Return Date").grid(column=0, row=7)
    entry_date_return = Entry(main_window)
    entry_date_return.grid(column=2, row=7)

    # Row input for delete
    Label(main_window, text="Row").grid(column=3, row=5)
    entry_row = Entry(main_window)
    entry_row.grid(column=4, row=5)

    # Buttons
    Button(main_window, text="Append Details", command=append_name).grid(column=3, row=2)
    Button(main_window, text="Print", command=entry_print).grid(column=4, row=2)
    Button(main_window, text="Delete Row", command=delete_row).grid(column=5, row=5)
    Button(main_window, text="Quit", command=quit_app).grid(column=6, row=7)

    # Headers
    headers = ["Row", "Customer Name", "Receipt", "Item", "Qty", "Hired", "Return"]
    for i, h in enumerate(headers):
        Label(main_window, text=h, font='bold').grid(column=i, row=8)


# ---------------- VALIDATION ----------------
def check_input(name, receipt, item, quantity, return_date):

    # Check empty fields
    if name == "" or receipt == "" or item == "" or quantity == "" or return_date == "":
        messagebox.showerror("Input Error", "All fields must be filled in")
        return False

    # Name must contain only letters
    if not name.replace(" ", "").isalpha():
        messagebox.showerror("Input Error", "Customer name must contain letters only")
        return False

    # Receipt must be numbers only
    if not receipt.isdigit():
        messagebox.showerror("Input Error", "Receipt number must be numbers only")
        return False

    # Item must contain only letters
    if not item.replace(" ", "").isalpha():
        messagebox.showerror("Input Error", "Item must contain letters only")
        return False

    # Quantity must be numeric
    if not quantity.isdigit():
        messagebox.showerror("Input Error", "Quantity must be a number")
        return False

    return True


# ---------------- MAIN ----------------
def main():
    global main_window

    main_window = Tk()
    main_window.title("Hire System")

    setup_buttons()
    main_window.mainloop()


main()
