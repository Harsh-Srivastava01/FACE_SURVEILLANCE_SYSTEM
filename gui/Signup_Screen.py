import tkinter as tk
from gui import Login_Screen
from PIL import Image, ImageTk
from tkinter import messagebox
import pyrebase.pyrebase as pyrebase

def switch_page(frame, page):
        # Clear the frame by destroying all children
        for fm in frame.winfo_children():
            fm.destroy()
            frame.update()
        # Call the page (Product_Screen.product_page) to add its widgets to the frame
        page(frame)

def signup(login_page_fm):
    
    firebaseConfig={
        'apiKey': "AIzaSyC0NfBA48Ls_zsPgSvlN3ecFKy_d3tCd60",
        'authDomain': "face-surveillance-system.firebaseapp.com",
        'projectId': "face-surveillance-system",
        'databaseURL':"https://face-surveillance-system-default-rtdb.firebaseio.com/",
        'storageBucket': "face-surveillance-system.firebasestorage.app",
        'messagingSenderId': "975601623225",
        'appId': "1:975601623225:web:60c57ce3db65fc88b33b68",
        'measurementId': "G-2YWTJNFC3D"
    
        }
    
    firebase=pyrebase.initialize_app(firebaseConfig)
    auth=firebase.auth()
    
    def signupfun():
        print ("Sign up...")
        email=email_entry.get()
        print(email)

        password=password_entry.get()
        print(password)
        try:
            user=auth.create_user_with_email_and_password(email,password)
            messagebox.showinfo("Message from SurveilX", "New user created")
            print("New user created")
            switch_page(login_page_fm, Login_Screen.login)
        except :
            messagebox.showinfo("Message from SurveilX", "Email already exists")
            print("Email already exists")
    
    create_account_fm = tk.Frame(login_page_fm,bg='black')
    
    logo_image = Image.open('gui/ima/logo1.png')  
    resize_logo_image = logo_image.resize((300, 100))
    tkimage_logo_image = ImageTk.PhotoImage(resize_logo_image)
    
    logo_label = tk.Label(create_account_fm, image=tkimage_logo_image, bg='black')
    logo_label.image = tkimage_logo_image 
    logo_label.pack(pady=30)
    
    title_label = tk.Label(create_account_fm, text="Sign up to SurveilX", font=("Arial", 30, "bold"), fg="#624CAB", bg="black")
    title_label.pack(pady=40)
    
    # Add the Email Address label and entry
    email_label = tk.Label(create_account_fm, text="Email Address", font=("Arial", 12), fg="ghost white", bg="black")
    email_label.pack(pady=(40, 5))
    email_entry = tk.Entry(create_account_fm, font=("Arial", 12), width=30, bd=1)
    email_entry.pack()
    
    # Add the Password label and entry
    password_label = tk.Label(create_account_fm, text="Password", font=("Arial", 12), fg="ghost white", bg="black")
    password_label.pack(pady=(20, 5))
    password_entry = tk.Entry(create_account_fm, font=("Arial", 12), width=30, bd=1, show="*")
    password_entry.pack()
    
    # Add the Log in buttoAAA
    signup_button = tk.Button(create_account_fm, text="Sign up", font=("Arial", 14), bg="#7B3DF2", fg="ghost white", relief="flat", width=20,command= signupfun)
    signup_button.pack(pady=20)
    
    or_label = tk.Label(create_account_fm, text="────────────────── OR ──────────────────", font=("Arial", 12), fg="#808080", bg="black")
    or_label.pack(pady=(10))
    
    text_label = tk.Label(create_account_fm, text="Have an account?", font=("Arial", 12), fg="ghost white", bg="black")
    text_label.pack() 
    
    login_Button = tk.Button(create_account_fm, text="Log in", font=("Arial", 12), fg="#7B3DF2", bg="black", relief="flat",command=lambda:switch_page(frame=login_page_fm,page=Login_Screen.login))
    login_Button.pack()
    
    create_account_fm.pack(fill=tk.BOTH,expand=True)