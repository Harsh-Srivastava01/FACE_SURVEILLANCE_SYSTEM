import tkinter as tk
from gui import login_Screen
root = tk.Tk()

def switch_page(frame,page):
     
    for fm in frame.winfo_children():
        fm.destroy()
        root.update()
    page(frame)

def home_page(main_fm):
    home_page_fm = tk.Frame(main_fm,bg='black')
    
    
    # Add the logo (placeholder for now)
    logo_label = tk.Label(home_page_fm , text="⬢", font=("Arial", 48), fg="#7B3DF2", bg="black")
    logo_label.pack(pady=50)
    
    # Add the title text
    title_label = tk.Label(home_page_fm , text="SurveilX - Your Trusted Face Surveillance System", font=("Arial", 18, "bold"), fg="white", bg="black")
    title_label.pack()
    
    # Add the subtitle text
    subtitle_label = tk.Label(home_page_fm , text="Ensuring safety and security with advanced face recognition technology.", font=("Arial", 12), fg="white", bg="black")
    subtitle_label.pack(pady=10)
    
    # Add the continue button
    continue_button = tk.Button(home_page_fm , text="Continue", font=("Arial", 14), bg="#7B3DF2", fg="white", relief="flat", width=15,
                                command=lambda:switch_page(frame=home_page_fm,page=login_Screen.login))
    continue_button.pack(pady=50)

    home_page_fm.pack(fill=tk.BOTH,expand=True)
