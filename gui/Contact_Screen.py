import tkinter as tk 
#from tkinter import ttk, messagebox
from PIL import Image, ImageTk

def contact_page(main_fm):
    contact_page_fm = tk.Frame(main_fm, bg='black')
    
    contact_image = Image.open('gui/ima/contact_image.png')  
    
    # Resize the image in the given (width, height)
    resize_logo_image = contact_image.resize((600, 400))
    
    # Conver the image in TkImage
    tkimage_logo_image = ImageTk.PhotoImage(resize_logo_image)

    # Add the logo to the label
    contact_image_lb = tk.Label(contact_page_fm, image=tkimage_logo_image, bg='black')
    contact_image_lb.image = tkimage_logo_image  # Keep a reference to avoid garbage collection
    contact_image_lb.pack(pady=50,side='left')
    
    title_label = tk.Label(contact_page_fm, text="Contact Us", font=("Arial", 30, "bold"), fg="#624CAB", bg="black")
    title_label.pack(pady=40)
    
    member_1_title_lb = tk.Label(contact_page_fm , text=' 1st Mayank Srivastava \n  Computer Science Engineering \n United College of Engineering & Research \n Prayagraj, India \n Email:- mayanksrivastava12503@gmail.com ', font=("Arial", 14), fg="white", bg="black")     
    member_1_title_lb.pack(pady=10)
    
    member_2_title_lb = tk.Label(contact_page_fm , text=' 2nd Pavan Singh \n  Computer Science Engineering \n United College of Engineering & Research \n Prayagraj, India \n Email:- pavansingh.prime.555@gmail.com ', font=("Arial", 14), fg="white", bg="black")     
    member_2_title_lb.pack(pady=10)
    
    member_3_title_lb = tk.Label(contact_page_fm , text=' 3rd Harsh Srivastava \n  Computer Science Engineering \n United College of Engineering & Research \n Prayagraj, India \n Email:- harsh.hsrivastava@gmail.com ', font=("Arial", 14), fg="white", bg="black")     
    member_3_title_lb.pack(pady=10)
    
    member_4_title_lb = tk.Label(contact_page_fm , text=' 4th Pratham Kumar \n  Computer Science Engineering \n United College of Engineering & Research \n Prayagraj, India \n Email:- prathamkumar106484@gmail.com ', font=("Arial", 14), fg="white", bg="black")     
    member_4_title_lb.pack(pady=10)
    
    contact_page_fm.pack(fill=tk.BOTH, expand=True)
