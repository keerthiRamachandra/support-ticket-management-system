from tkinter import *
from tkinter import messagebox

users = {
    "admin": {"password": "admin123", "role": "Admin"},
    "user": {"password": "user123", "role": "User"}
}

tickets = []

def login():
    username = username_entry.get()
    password = password_entry.get()

    if username in users and users[username]["password"] == password:
        role = users[username]["role"]
        login_window.destroy()

        if role == "Admin":
            admin_dashboard()
        else:
            user_dashboard(username)

    else:
        messagebox.showerror("Error", "Invalid Username or Password")



def user_dashboard(username):

    user_window = Tk()
    user_window.title("User Dashboard")
    user_window.geometry("500x450")

    Label(user_window,
          text="User Dashboard",
          font=("Arial", 16, "bold")).pack(pady=10)

    Label(user_window, text="Ticket Title").pack()
    title_entry = Entry(user_window, width=40)
    title_entry.pack()

    Label(user_window, text="Description").pack()

    description = Text(user_window, width=40, height=6)
    description.pack()

    def submit_ticket():

        title = title_entry.get()
        desc = description.get("1.0", END).strip()

        if title == "" or desc == "":
            messagebox.showwarning("Warning", "Fill all fields")
            return

        ticket = {
            "User": username,
            "Title": title,
            "Description": desc,
            "Status": "Open"
        }

        tickets.append(ticket)

        messagebox.showinfo("Success",
                            "Ticket Submitted Successfully")

        title_entry.delete(0, END)
        description.delete("1.0", END)

    Button(user_window,
           text="Submit Ticket",
           command=submit_ticket,
           bg="green",
           fg="white").pack(pady=10)

    user_window.mainloop()



def admin_dashboard():

    admin_window = Tk()
    admin_window.title("Admin Dashboard")
    admin_window.geometry("700x500")

    Label(admin_window,
          text="Admin Dashboard",
          font=("Arial", 16, "bold")).pack()

    listbox = Listbox(admin_window,
                      width=100,
                      height=20)

    listbox.pack(pady=10)

    def refresh():

        listbox.delete(0, END)

        if len(tickets) == 0:
            listbox.insert(END, "No Tickets Available")
            return

        for i, ticket in enumerate(tickets):

            listbox.insert(
                END,
                f"{i+1}. User: {ticket['User']} | "
                f"Title: {ticket['Title']} | "
                f"Status: {ticket['Status']}"
            )

    def close_ticket():

        selected = listbox.curselection()

        if not selected:
            messagebox.showwarning("Warning",
                                   "Select a Ticket")
            return

        index = selected[0]

        if index < len(tickets):
            tickets[index]["Status"] = "Closed"

        refresh()

    Button(admin_window,
           text="Refresh Tickets",
           command=refresh,
           bg="blue",
           fg="white").pack(pady=5)

    Button(admin_window,
           text="Close Selected Ticket",
           command=close_ticket,
           bg="red",
           fg="white").pack()

    refresh()

    admin_window.mainloop()




login_window = Tk()

login_window.title("Support Ticket Management System")
login_window.geometry("350x250")

Label(login_window,
      text="Support Ticket Management System",
      font=("Arial", 14, "bold")).pack(pady=10)

Label(login_window, text="Username").pack()

username_entry = Entry(login_window)
username_entry.pack()

Label(login_window, text="Password").pack()

password_entry = Entry(login_window, show="*")
password_entry.pack()

Button(login_window,
       text="Login",
       command=login,
       bg="green",
       fg="white").pack(pady=20)

login_window.mainloop()