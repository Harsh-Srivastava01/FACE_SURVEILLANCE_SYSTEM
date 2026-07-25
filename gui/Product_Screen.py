import tkinter as tk
from Basic_Program import Basic_Main_Program_V1
from PIL import Image, ImageTk
import session
#from Main_Frame import switch_page
#import Login_Screen
from gui import Login_Screen

def switch_page(frame, page):
        # Clear the frame by destroying all children
        for fm in frame.winfo_children():
            fm.destroy()
            frame.update()
        # Call the page (Product_Screen.product_page) to add its widgets to the frame
        page(frame)

def crowd_count():
    Basic_Main_Program_V1.Camera('CC')


def product_page(main_fm):
    product_page_fm = tk.Frame(main_fm,bg='black')
    

    
    if session.logged_in_user:
        user_frame = tk.Frame(product_page_fm, bg="#1a1a1a", highlightbackground="#7B3DF2", highlightthickness=2)
        user_frame.pack(pady=10, padx=20, anchor="ne")

        user_icon = tk.Label(user_frame, text="👤:-", font=("Arial", 14), bg="#1a1a1a", fg="#7B3DF2")
        user_icon.pack(side="left", padx=(10, 5))

        user_text = tk.Label(user_frame, text=f"{session.logged_in_user}", font=("Arial", 12, "bold"), 
                             bg="#1a1a1a", fg="white")
        user_text.pack(side="left", padx=(0, 10))
    

    def logout():
        session.logged_in_user = None
        print (session.logged_in_user)
        switch_page(product_page_fm, Login_Screen.login)


    logout_btn = tk.Button(product_page_fm, text="Logout", font=("Arial", 12), bg="red", fg="white", command=logout)
    logout_btn.place(x=20, y=20)  # Customize placement


    
    product_page_lb = tk.Label(product_page_fm , text='Product from SurveilX',font=("Arial", 30, "bold"), fg="#624CAB", bg="black")     
    product_page_lb.pack(pady=40)
    

    product_page_title_lb = tk.Label(product_page_fm , text='Elevate Security with SurveilX: The Future of Face Surveillance',font=("Arial", 20), fg="#74f0ed", bg="black")     
    product_page_title_lb.pack()

    product_page_subtitle_lb = tk.Label(product_page_fm , text='Precision. Protection. Peace of Mind.', font=("Arial", 12), fg="white", bg="black")     
    product_page_subtitle_lb.pack()
   
    space_lb = tk.Label(product_page_fm , text='', bg="black")     
    space_lb.pack(pady=25)

    # Adding buttons

    catch_watch_button_image = Image.open('gui/ima/CatchWatch_You.png')  
    resize_catch_watch_button_image = catch_watch_button_image.resize((250, 70))
    tkimage_catch_watch_button__image = ImageTk.PhotoImage(resize_catch_watch_button_image)

    catch_watch_button__image_label = tk.Label(product_page_fm, image=tkimage_catch_watch_button__image, bg='black')
    catch_watch_button__image_label.image = tkimage_catch_watch_button__image

    catch_watch_button = tk.Button(product_page_fm, image=tkimage_catch_watch_button__image, bg="black", relief="flat",command= crowd_count)
    catch_watch_button.pack()
    



    missing_report_button_image = Image.open('gui/ima/Missing_Report.png')  
    resize_missing_report_button_image = missing_report_button_image.resize((250, 70))
    tkimage_missing_report_button__image = ImageTk.PhotoImage(resize_missing_report_button_image)

    missing_report_button__image_label = tk.Label(product_page_fm, image=tkimage_missing_report_button__image, bg='black')
    missing_report_button__image_label.image = tkimage_missing_report_button__image

    missing_report_button = tk.Button(product_page_fm, image=tkimage_missing_report_button__image,  bg="black", relief="flat",command= crowd_count)
    missing_report_button.pack()
    
    '''
    crowd_count_button_image = Image.open('gui/ima/Crowd_Count.png')  
    resize_crowd_count_button_image = crowd_count_button_image.resize((250, 70))
    tkimage_crowd_count_button__image = ImageTk.PhotoImage(resize_crowd_count_button_image)
    
    crowd_count_button__image_label = tk.Label(product_page_fm, image=tkimage_crowd_count_button__image, bg='black')
    crowd_count_button__image_label.image = tkimage_crowd_count_button__image

    crowd_count_button = tk.Button(product_page_fm, image=tkimage_crowd_count_button__image , bg="black", relief="flat",command= crowd_count)
    crowd_count_button.pack()


    smart_attendance_button_image = Image.open('gui/ima/Smart_Attendance.png')  
    resize_smart_attendance_button_image = smart_attendance_button_image.resize((250, 70))
    tkimage_smart_attendance_button__image = ImageTk.PhotoImage(resize_smart_attendance_button_image)

    smart_attendance_button__image_label = tk.Label(product_page_fm, image=tkimage_smart_attendance_button__image, bg='black')
    smart_attendance_button__image_label.image = tkimage_smart_attendance_button__image

    smart_attendance_button = tk.Button(product_page_fm, image=tkimage_smart_attendance_button__image, bg="black", relief="flat")
    smart_attendance_button.pack()
    '''
   
    product_page_fm.pack(fill=tk.BOTH,expand=True)
    