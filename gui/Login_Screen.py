import tkinter as tk
from gui import Product_Screen
from gui import Signup_Screen
from PIL import Image, ImageTk
from tkinter import messagebox
import session
import pyrebase.pyrebase as pyrebase





def switch_page(frame, page):
        # Clear the frame by destroying all children
        for fm in frame.winfo_children():
            fm.destroy()
            frame.update()
        # Call the page (Product_Screen.product_page) to add its widgets to the frame
        page(frame)
   
def login(home_page_fm):
    
    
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
    
    def loginfun():
        email = email_entry.get()
        password = password_entry.get()
        try:
            #login = firebase.auth().sign_in_with_email_and_password(email, password)
            login=auth.sign_in_with_email_and_password(email,password)
            messagebox.showinfo("Message from SurveilX", "Successfully Logged in!")

            # 🔐 Save user session in memory
            session.logged_in_user = email
            print (session.logged_in_user)
           
            switch_page(login_page_fm, Product_Screen.product_page)
            
        except :
                messagebox.showinfo("Message from SurveilX", "Invalid email or password!")


    

    # Create the main window
    #login_page_fm = tk.Frame(home_page_fm,bg='black')
    login_page_fm = tk.Frame(home_page_fm, bg='black')
    #login_page_fm.title("FaceWatch Login")
    #login_page_fm.geometry("800x600")
    #login_page_fm.configure(bg="white")
    
    
    # Load the image
    logo_image = Image.open('gui/ima/logo1.png')  
    
    # Resize the image in the given (width, height)
    resize_logo_image = logo_image.resize((300, 100))
    
    # Conver the image in TkImage
    tkimage_logo_image = ImageTk.PhotoImage(resize_logo_image)

    # Add the logo to the label
    logo_label = tk.Label(login_page_fm, image=tkimage_logo_image, bg='black')
    logo_label.image = tkimage_logo_image  # Keep a reference to avoid garbage collection
    logo_label.pack(pady=30)
    
    
    login_image = Image.open('gui/ima/login_image.png')  
    
    # Resize the image in the given (width, height)
    resize_logo_image = login_image.resize((600, 400))
    
    # Conver the image in TkImage
    tkimage_logo_image = ImageTk.PhotoImage(resize_logo_image)

    # Add the logo to the label
    login_image_lb = tk.Label(login_page_fm, image=tkimage_logo_image, bg='black')
    login_image_lb.image = tkimage_logo_image  # Keep a reference to avoid garbage collection
    login_image_lb.pack(pady=50,side='left')

    # Add the title text
    title_label = tk.Label(login_page_fm, text="Log in to SurveilX", font=("Arial", 30, "bold"), fg="#624CAB", bg="black")
    title_label.pack(pady=40)
    
    # Add the Email Address label and entry
    email_label = tk.Label(login_page_fm, text="Email Address", font=("Arial", 12), fg="ghost white", bg="black")
    email_label.pack(pady=(40, 5))
    email_entry = tk.Entry(login_page_fm, font=("Arial", 12), width=30, bd=1)
    email_entry.pack()
    
    # Add the Password label and entry
    password_label = tk.Label(login_page_fm, text="Password", font=("Arial", 12), fg="ghost white", bg="black")
    password_label.pack(pady=(20, 5))
    password_entry = tk.Entry(login_page_fm, font=("Arial", 12), width=30, bd=1, show="*")
    password_entry.pack()
    
    # Add the Log in buttoAAA
    login_button = tk.Button(login_page_fm, text="Log in", font=("Arial", 14), bg="#7B3DF2", fg="ghost white", relief="flat", width=20,command= loginfun)
    login_button.pack(pady=20)
    
    or_label = tk.Label(login_page_fm, text="────────────────── OR ──────────────────", font=("Arial", 12), fg="#808080", bg="black")
    or_label.pack(pady=(10))
    
    text_label = tk.Label(login_page_fm, text="Don't have an account?", font=("Arial", 12), fg="ghost white", bg="black")
    text_label.pack()  
    
    signup_Button = tk.Button(login_page_fm, text="Sign up", font=("Arial", 12), fg="#7B3DF2", bg="black", relief="flat",command=lambda:switch_page(frame=home_page_fm,page=Signup_Screen.signup))
    signup_Button.pack()

    login_page_fm.pack(fill=tk.BOTH,expand=True)
'''
    def loginfun():
        print ("Log in...")
        email=email_entry.get()
        print (email)

        password=password_entry.get()
        print (password)
        try:
            login=auth.sign_in_with_email_and_password(email,password)
            messagebox.showinfo("Message from SurveilX", "Successfully Logged in!")
            print("Successfully Logged in!")

            # Call the product screen here
            switch_page(home_page_fm, Product_Screen.product_page)
            # Save user session

        except :
            messagebox.showinfo("Message from SurveilX", "Invalid email or password!")
            print("Invalid email or password!")

'''