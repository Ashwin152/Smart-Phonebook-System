import tkinter as tk
from tkinter import messagebox, ttk

# --------------------- BST NODE CLASS --------------------- #
class Node:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
        self.left = None
        self.right = None

# --------------------- BST CLASS --------------------- #
class PhonebookBST:
    def __init__(self):
        self.root = None

    def insert(self, name, phone, email):
        if self.root is None:
            self.root = Node(name, phone, email)
        else:
            self._insert(self.root, name, phone, email)

    def _insert(self, current, name, phone, email):
        if name.lower() < current.name.lower():
            if current.left is None:
                current.left = Node(name, phone, email)
            else:
                self._insert(current.left, name, phone, email)
        elif name.lower() > current.name.lower():
            if current.right is None:
                current.right = Node(name, phone, email)
            else:
                self._insert(current.right, name, phone, email)
        else:
            current.phone = phone
            current.email = email

    def search_by_name(self, name):
        return self._search_by_name(self.root, name)

    def _search_by_name(self, node, name):
        if node is None:
            return None
        if name.lower() == node.name.lower():
            return node
        elif name.lower() < node.name.lower():
            return self._search_by_name(node.left, name)
        else:
            return self._search_by_name(node.right, name)

    def search_by_phone(self, phone):
        return self._search_by_phone(self.root, phone)

    def _search_by_phone(self, node, phone):
        if node is None:
            return None
        if node.phone == phone:
            return node
        left_search = self._search_by_phone(node.left, phone)
        if left_search:
            return left_search
        return self._search_by_phone(node.right, phone)

    def inorder(self):
        contacts = []
        self._inorder(self.root, contacts)
        return contacts

    def _inorder(self, node, contacts):
        if node:
            self._inorder(node.left, contacts)
            contacts.append((node.name, node.phone, node.email))
            self._inorder(node.right, contacts)

    def delete(self, name):
        self.root, deleted = self._delete(self.root, name)
        return deleted

    def _delete(self, node, name):
        if node is None:
            return node, False

        deleted = False
        if name.lower() < node.name.lower():
            node.left, deleted = self._delete(node.left, name)
        elif name.lower() > node.name.lower():
            node.right, deleted = self._delete(node.right, name)
        else:
            deleted = True
            # Case 1: No child
            if node.left is None:
                return node.right, deleted
            elif node.right is None:
                return node.left, deleted
            # Case 2: Two children
            min_larger_node = self._min_value_node(node.right)
            node.name, node.phone, node.email = min_larger_node.name, min_larger_node.phone, min_larger_node.email
            node.right, _ = self._delete(node.right, min_larger_node.name)
        return node, deleted

    def _min_value_node(self, node):
        while node.left:
            node = node.left
        return node

# --------------------- LOGIN --------------------- #
def login():
    user = user_entry.get()
    pwd = pass_entry.get()

    if user == "admin" and pwd == "1234":
        login_window.destroy()
        open_phonebook()
    else:
        messagebox.showerror("Access Denied", "Invalid username or password!")

# --------------------- PHONEBOOK FUNCTIONS --------------------- #
def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not phone:
        messagebox.showwarning("Input Error", "Name and Phone are required!")
        return
    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Invalid Phone", "Phone number must be 10 digits!")
        return
    if "@" not in email and email != "":
        messagebox.showerror("Invalid Email", "Email must contain '@' symbol!")
        return

    phonebook.insert(name, phone, email)
    messagebox.showinfo("✅ Success", f"Contact {name} added successfully!")
    clear_entries()

def delete_contact():
    name = name_entry.get().strip()
    if not name:
        messagebox.showwarning("Input Error", "Please enter a name to delete!")
        return
    deleted = phonebook.delete(name)
    if deleted:
        messagebox.showinfo("🗑️ Deleted", f"Contact '{name}' removed successfully!")
    else:
        messagebox.showerror("Not Found", f"No contact found for '{name}'!")
    clear_entries()

def search_name():
    name = name_entry.get().strip()
    contact = phonebook.search_by_name(name)
    if contact:
        messagebox.showinfo("🔍 Found", f"Name: {contact.name}\nPhone: {contact.phone}\nEmail: {contact.email}")
    else:
        messagebox.showerror("❌ Not Found", f"No contact found for {name}")

def search_number():
    phone = phone_entry.get().strip()
    contact = phonebook.search_by_phone(phone)
    if contact:
        messagebox.showinfo("🔍 Found", f"Name: {contact.name}\nPhone: {contact.phone}\nEmail: {contact.email}")
    else:
        messagebox.showerror("❌ Not Found", f"No contact found with number {phone}")

def view_all():
    contacts = phonebook.inorder()
    if not contacts:
        messagebox.showinfo("Phonebook", "No contacts available.")
    else:
        sorted_contacts = "\n".join([f"{n} : {p} ({e})" for n, p, e in contacts])
        messagebox.showinfo("📖 All Contacts (A–Z)", sorted_contacts)

def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

# --------------------- MAIN INTERFACE --------------------- #
def open_phonebook():
    global name_entry, phone_entry, email_entry

    root = tk.Tk()
    root.title("📘 Modern Phonebook")
    root.geometry("450x500")
    root.config(bg="#e3f2fd")

    # Header
    header = tk.Label(root, text="📘 Smart Phonebook System", bg="#0d47a1", fg="white", font=("Segoe UI", 18, "bold"), pady=12)
    header.pack(fill="x")

    frame = tk.Frame(root, bg="#bbdefb", bd=3, relief="ridge")
    frame.pack(pady=20, padx=20, fill="both", expand=True)

    # Fields
    tk.Label(frame, text="👤 Name:", bg="#bbdefb", font=("Arial", 12, "bold")).pack(pady=5)
    name_entry = tk.Entry(frame, width=40, font=("Arial", 11))
    name_entry.pack(pady=5)

    tk.Label(frame, text="📞 Phone:", bg="#bbdefb", font=("Arial", 12, "bold")).pack(pady=5)
    phone_entry = tk.Entry(frame, width=40, font=("Arial", 11))
    phone_entry.pack(pady=5)

    tk.Label(frame, text="✉️ Email:", bg="#bbdefb", font=("Arial", 12, "bold")).pack(pady=5)
    email_entry = tk.Entry(frame, width=40, font=("Arial", 11))
    email_entry.pack(pady=5)

    # Buttons
    button_frame = tk.Frame(frame, bg="#bbdefb")
    button_frame.pack(pady=10)

    btn_style = {"width": 18, "font": ("Segoe UI", 10, "bold"), "pady": 5}

    tk.Button(button_frame, text="➕ Add Contact", bg="#43a047", fg="white", command=add_contact, **btn_style).grid(row=0, column=0, padx=5, pady=5)
    tk.Button(button_frame, text="🔍 Search by Name", bg="#1e88e5", fg="white", command=search_name, **btn_style).grid(row=0, column=1, padx=5, pady=5)
    tk.Button(button_frame, text="📱 Search by Number", bg="#00acc1", fg="white", command=search_number, **btn_style).grid(row=1, column=0, padx=5, pady=5)
    tk.Button(button_frame, text="🗑️ Delete Contact", bg="#e53935", fg="white", command=delete_contact, **btn_style).grid(row=1, column=1, padx=5, pady=5)
    tk.Button(button_frame, text="📖 View All (A–Z)", bg="#8e24aa", fg="white", command=view_all, **btn_style).grid(row=2, column=0, padx=5, pady=5)
    tk.Button(button_frame, text="♻️ Clear Fields", bg="#fbc02d", fg="white", command=clear_entries, **btn_style).grid(row=2, column=1, padx=5, pady=5)

    # Footer
    tk.Label(root, text="💙 Developed with Tkinter GUI", bg="#0d47a1", fg="white", font=("Arial", 10, "italic")).pack(fill="x", side="bottom")

    root.mainloop()

# --------------------- START APP --------------------- #
phonebook = PhonebookBST()

login_window = tk.Tk()
login_window.title("🔐 Login - Phonebook")
login_window.geometry("320x220")
login_window.config(bg="#c5cae9")

tk.Label(login_window, text="🔑 Secure Login", font=("Segoe UI", 16, "bold"), bg="#303f9f", fg="white", pady=10).pack(fill="x")
tk.Label(login_window, text="Username:", bg="#c5cae9", font=("Arial", 11, "bold")).pack(pady=5)
user_entry = tk.Entry(login_window, font=("Arial", 11))
user_entry.pack(pady=3)
tk.Label(login_window, text="Password:", bg="#c5cae9", font=("Arial", 11, "bold")).pack(pady=5)
pass_entry = tk.Entry(login_window, show="*", font=("Arial", 11))
pass_entry.pack(pady=3)
tk.Button(login_window, text="Login", bg="#3949ab", fg="white", width=12, command=login, font=("Arial", 11, "bold")).pack(pady=12)

login_window.mainloop()
