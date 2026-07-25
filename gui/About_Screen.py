import tkinter as tk
from PIL import Image, ImageTk

def about_page(main_fm):
    about_page_fm = tk.Frame(main_fm,bg='black')
     
    #about_page_lb = tk.Label(about_page_fm, text="About Page", font=("Arial", 25, "bold"), fg="#624CAB", bg="black")
    #about_page_lb.pack(pady=40)
    
    about_image = Image.open('gui/ima/aboutus_image.png')  
    
    # Resize the image in the given (width, height)
    resize_logo_image = about_image.resize((600, 400))
    
    # Conver the image in TkImage
    tkimage_logo_image = ImageTk.PhotoImage(resize_logo_image)

    # Add the logo to the label
    about_image_lb = tk.Label(about_page_fm, image=tkimage_logo_image, bg='black')
    about_image_lb.image = tkimage_logo_image  # Keep a reference to avoid garbage collection
    about_image_lb.pack(pady=50,side='left')
    
    title1_label = tk.Label(about_page_fm , text='About SurveilX - Smart Face Surveillance System',font=("Arial", 25, "bold"), fg="#624CAB", bg="black")      
    title1_label.pack(pady=20)
    
    content1_label = tk.Label(about_page_fm , text='Welcome to the Face Surveillance System — an innovative solution designed to enhance security through \n intelligent facial recognition technology. \n Our app leverages advanced machine learning and computer vision techniques to detect, recognize, and \n monitor individuals in real-time. Whether it is for school campuses, workplaces, or public spaces, the Face \n Surveillance System ensures a smarter and more reliable approach to surveillance.',font=('arial',12) , fg = 'white',bg='black',justify="left")      
    content1_label.pack(pady=10)
    
    
    title2_label = tk.Label(about_page_fm , text='Key Features',font=('arial',15) , fg = 'white',bg='black')      
    title2_label.pack(pady=20)
    
    content2_label = tk.Label(about_page_fm , text=' ● Real-time face detection and recognition \n ● Instant alert notifications for unidentified or flagged individuals \n ● Seamless integration with external camera systems \n ● User-friendly dashboard for monitoring and management \n ● Secure data handling with privacy-focused design',font=('arial',12) , fg = 'white',bg='black',justify="left")      
    content2_label.pack(pady=10)
    
    title3_label = tk.Label(about_page_fm , text='Our Mission',font=('arial',15) , fg = 'white',bg='black')      
    title3_label.pack(pady=20)
    
    content3_label = tk.Label(about_page_fm , text='To provide a reliable, efficient, and intelligent surveillance tool that empowers organizations to ensure safety\n while respecting privacy.',font=('arial',12) , fg = 'white',bg='black',justify="left")      
    content3_label.pack(pady=10)
    
    title4_label = tk.Label(about_page_fm , text='Developed As a Final Year Project',font=('arial',15) , fg = 'white',bg='black')      
    title4_label.pack(pady=20)
    
    content4_label = tk.Label(about_page_fm , text='This system was created as part of a final year academic project, driven by a passion for security technology.\n Our goal is to bring academic innovation to real-world application.\n Thank you for using Face Surveillance System. Your safety, reimagined.',font=('arial',12) , fg = 'white',bg='black',justify="left")      
    content4_label.pack(pady=10)
    
    about_page_fm.pack(fill=tk.BOTH,expand=True)