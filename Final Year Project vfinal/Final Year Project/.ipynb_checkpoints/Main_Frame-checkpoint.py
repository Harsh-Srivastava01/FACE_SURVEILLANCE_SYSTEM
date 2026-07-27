import tkinter as tk
from gui import login_Screen







root = tk.Tk()
root.geometry('800x600')
root.title('Smart Watch')
    


def switch_indicator(indicator_lb,page):
    
    for child in options_fm.winfo_children():
        if isinstance(child,tk.Label):
            child['bg'] = 'SystemButtonFace'
    
    indicator_lb['bg'] = '#0097e8'
     
    for fm in main_fm.winfo_children():
        fm.destroy()
        root.update()
    page()
        


def switch_page(frame,page):
     
    for fm in frame.winfo_children():
        fm.destroy()
        root.update()
    page(frame)


options_fm = tk.Frame(root)


home_btn = tk.Button(options_fm,text='HOME',font=('Arial',13),
                     bd=0,fg='#0097e8',activeforeground='#0097e8',
                     command=lambda:switch_indicator(indicator_lb=home_indicator_lb,
                                                     page=home_page),bg='black')
home_btn.place(x=0,y=0,width=125)

home_indicator_lb = tk.Label(options_fm,bg='#0097e8')
home_indicator_lb.place(x=20,y=30,width=80,height=4)

product_btn = tk.Button(options_fm,text='PRODUCTS',font=('Arial',13),
                     bd=0,fg='#0097e8',activeforeground='#0097e8',
                     command=lambda:switch_indicator(indicator_lb=product_indicator_lb,
                                                     page=product_page),bg='black')
product_btn.place(x=125,y=0,width=125)


product_indicator_lb = tk.Label(options_fm)
product_indicator_lb.place(x=137,y=30,width=100,height=4)

contact_btn = tk.Button(options_fm,text='CONTACTS',font=('Arial',13),
                     bd=0,fg='#0097e8',activeforeground='#0097e8',
                     command=lambda:switch_indicator(indicator_lb=contact_indicator_lb,
                                                     page=contact_page),bg='black')
contact_btn.place(x=250,y=0,width=125)


contact_indicator_lb = tk.Label(options_fm)
contact_indicator_lb.place(x=269,y=30,width=90,height=4)


about_btn = tk.Button(options_fm,text='ABOUT',font=('Arial',13),
                     bd=0,fg='#0097e8',activeforeground='#0097e8',
                     command=lambda:switch_indicator(indicator_lb=about_indicator_lb,
                                                     page=about_page),bg='black')
about_btn.place(x=375,y=0,width=125)


about_indicator_lb = tk.Label(options_fm)
about_indicator_lb.place(x=400,y=30,width=80,height=4)

options_fm.pack(pady=5)
options_fm.configure(width=500,height=35)


def home_page():
    home_page_fm = tk.Frame(main_fm,bg='black')
    
    
    # Add the logo (placeholder for now)
    logo_label = tk.Label(home_page_fm , text="⬢", font=("Arial", 48), fg="#7B3DF2", bg="black")
    logo_label.pack(pady=50)
    
    # Add the title text
    title_label = tk.Label(home_page_fm , text="FaceWatch - Your Trusted Face Surveillance System", font=("Arial", 18, "bold"), fg="white", bg="black")
    title_label.pack()
    
    # Add the subtitle text
    subtitle_label = tk.Label(home_page_fm , text="Ensuring safety and security with advanced face recognition technology.", font=("Arial", 12), fg="white", bg="black")
    subtitle_label.pack(pady=10)
    
    # Add the continue button
    continue_button = tk.Button(home_page_fm , text="Continue", font=("Arial", 14), bg="#7B3DF2", fg="white", relief="flat", width=15,
                                command=lambda:switch_page(frame=home_page_fm,page=login_Screen.login))
    continue_button.pack(pady=50)

    home_page_fm.pack(fill=tk.BOTH,expand=True)
    




def product_page():
    product_page_fm = tk.Frame(main_fm,bg='black')
    
    product_page_lb = tk.Label(product_page_fm , text='products Page',
                    font=('arial',25) , fg = 'white',bg='black')      
    product_page_lb.pack(pady=80)
    
    product_page_fm.pack(fill=tk.BOTH,expand=True)
    


def contact_page():
    contact_page_fm = tk.Frame(main_fm,bg='black')
    
    contact_page_lb = tk.Label(contact_page_fm , text='contact Page',
                    font=('arial',25) , fg = 'white',bg='black')      
    contact_page_lb.pack(pady=80)
    
    contact_page_fm.pack(fill=tk.BOTH,expand=True)
    
    


def about_page():
    about_page_fm = tk.Frame(main_fm,bg='black')
    
    about_page_lb = tk.Label(about_page_fm , text='about Page',
                    font=('arial',25) , fg = 'white',bg='black')      
    about_page_lb.pack(pady=80)
    
    about_page_fm.pack(fill=tk.BOTH,expand=True)
    




main_fm = tk.Frame(root)
main_fm.pack(fill=tk.BOTH,expand=True)
home_page()
root.mainloop()