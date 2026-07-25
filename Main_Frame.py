import tkinter as tk
import session
from gui import Product_Screen
from gui import Contact_Screen
from gui import About_Screen
from gui import Login_Screen
from PIL import Image, ImageTk


root = tk.Tk()
root.state('zoomed') 
root.title('SurveilX')
root.iconbitmap('gui/ima/logo.ico')
root.configure(bg='#008080')


def switch_page(frame,page):
     
    for fm in frame.winfo_children():
        fm.destroy()
        root.update()
    page(frame)
   
def switch_indicator(indicator_lb,page):
    
    for child in options_fm.winfo_children():
        if isinstance(child,tk.Label):
            child['bg'] = 'SystemButtonFace'
    
    indicator_lb['bg'] = '#0097e8'
     
    for fm in main_fm.winfo_children():
        fm.destroy()
        root.update()
    page(main_fm)

logo_image = Image.open('gui/ima/logo1.png')  
resize_logo_image = logo_image.resize((200, 40))
tkimage_logo_image = ImageTk.PhotoImage(resize_logo_image)

logo_label = tk.Label(root, image=tkimage_logo_image, bg='#008080')
logo_label.image = tkimage_logo_image
logo_label.place(x=125,y=4)


options_fm = tk.Frame(root)


home_btn = tk.Button(options_fm,text='HOME',font=('Arial',13),
                     bd=0,fg='#0097e8',activeforeground='#0097e8',
                     command=lambda:switch_indicator(indicator_lb=home_indicator_lb,
                                                     page=home_page),bg='black')
home_btn.place(x=0,y=0,width=125)

home_indicator_lb = tk.Label(options_fm,bg='#0097e8')
home_indicator_lb.place(x=20,y=30,width=80,height=4)


contact_btn = tk.Button(options_fm,text='CONTACTS',font=('Arial',13),
                     bd=0,fg='#0097e8',activeforeground='#0097e8',
                     command=lambda:switch_indicator(indicator_lb=contact_indicator_lb,
                                                     page=Contact_Screen.contact_page),bg='black')
contact_btn.place(x=125,y=0,width=125)


contact_indicator_lb = tk.Label(options_fm)
contact_indicator_lb.place(x=137,y=30,width=100,height=4)


about_btn = tk.Button(options_fm,text='ABOUT',font=('Arial',13),
                     bd=0,fg='#0097e8',activeforeground='#0097e8',
                     command=lambda:switch_indicator(indicator_lb=about_indicator_lb,
                                                     page=About_Screen.about_page),bg='black')
about_btn.place(x=250,y=0,width=125)


about_indicator_lb = tk.Label(options_fm)
about_indicator_lb.place(x=269,y=30,width=90,height=4)

options_fm.pack(pady=5)
options_fm.configure(width=375,height=40)


def home_page(main_fm):
    home_page_fm = tk.Frame(main_fm,bg='black')


    def go_next():
        if session.logged_in_user:
            switch_page(frame=home_page_fm, page=Product_Screen.product_page)
        else:
            switch_page(frame=home_page_fm, page=Login_Screen.login)

        
    '''def go_next():
        if session.logged_in_user is not None:
            switch_page(home_page_fm, Product_Screen.product_page)
        else:
            switch_page(home_page_fm, Login_Screen.login)
    '''       
    # Load the image
    logo_image = Image.open('gui/ima/logo1.png')  
    
    # Resize the image in the given (width, height)
    resize_logo_image = logo_image.resize((300, 100))
    
    # Conver the image in TkImage
    tkimage_logo_image = ImageTk.PhotoImage(resize_logo_image)

    # Add the logo to the label
    logo_label = tk.Label(home_page_fm, image=tkimage_logo_image, bg='black')
    logo_label.image = tkimage_logo_image  # Keep a reference to avoid garbage collection
    logo_label.pack(pady=30)
 
    gif_path = "gui/ima/giphy.gif"  # Path to your GIF file
    gif = Image.open(gif_path)

    gif_label = tk.Label(home_page_fm, bg='black')
    gif_label.pack(pady=30)
    
    def update(ind):
        if not gif_label.winfo_exists():
            return  # Stop if label doesn't exist (page changed)
        try:
            gif.seek(ind)
            frame = ImageTk.PhotoImage(gif.copy())
            gif_label.configure(image=frame)
            gif_label.image = frame
            gif_label.after(100, update, (ind + 1) % gif.n_frames)
        except Exception as e:
            print("Error in animation update:", e)

    update(0)  # Start animation
    

    # Add the title text
    title_label = tk.Label(home_page_fm , text="SurveilX - Your Trusted Face Surveillance System", font=("Arial", 18, "bold"), fg="#624CAB", bg="black")
    title_label.pack()
    # Add the subtitle text
    subtitle_label = tk.Label(home_page_fm , text="Ensuring safety and security with advanced face recognition technology.", font=("Arial", 12), fg="white", bg="black")
    subtitle_label.pack(pady=10)
  
    continue_button = tk.Button(home_page_fm, text="Continue", font=("Arial", 14), bg="#7B3DF2", fg="white", relief="flat", width=15, command=go_next)
    continue_button.pack(pady=50)
  
    home_page_fm.pack(fill=tk.BOTH,expand=True)



main_fm = tk.Frame(root)
main_fm.pack(fill=tk.BOTH,expand=True)
# 🔐 Choose initial screen based on login session
if session.logged_in_user:
    switch_page(main_fm, Product_Screen.product_page)
else:
    home_page(main_fm)
    
root.mainloop()