import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("FaceWatch Login")
root.geometry("800x600")
root.configure(bg="white")

# Add the logo (placeholder for now)
logo_label = tk.Label(root, text="⬢", font=("Arial", 48), fg="#7B3DF2", bg="white")
logo_label.pack(pady=20)

# Add the title text
title_label = tk.Label(root, text="Log in to FaceWatch", font=("Arial", 18, "bold"), fg="black", bg="white")
title_label.pack()

# Add the Email Address label and entry
email_label = tk.Label(root, text="Email Address", font=("Arial", 12), fg="black", bg="white")
email_label.pack(pady=(40, 5))
email_entry = tk.Entry(root, font=("Arial", 14), width=30, bd=1)
email_entry.pack()

# Add the Password label and entry
password_label = tk.Label(root, text="Password", font=("Arial", 12), fg="black", bg="white")
password_label.pack(pady=(20, 5))
password_entry = tk.Entry(root, font=("Arial", 14), width=30, bd=1, show="*")
password_entry.pack()

# Add the Log in buttoAAA
login_button = tk.Button(root, text="Log in", font=("Arial", 14), bg="#7B3DF2", fg="white", relief="flat", width=20)
login_button.pack(pady=20)

# Add the "Forgot password" and "Create new Account" text
forgot_password_label = tk.Label(root, text="Forgot your password?", font=("Arial", 10), fg="gray", bg="white")
forgot_password_label.pack()

or_label = tk.Label(root, text="OR", font=("Arial", 10), fg="gray", bg="white")
or_label.pack()

create_account_label = tk.Label(root, text="create new Account", font=("Arial", 10), fg="#7B3DF2", bg="white")
create_account_label.pack(pady=5)

# Run the application
root.mainloop()
