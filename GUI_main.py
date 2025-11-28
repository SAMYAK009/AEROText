import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

root = tk.Tk()

root.configure(background="seashell2")

w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry("%dx%d+0+0" % (w, h))
root.title("GUI_main")

#-------function------------------------

def reg():

    from subprocess import call
    call(["python", "registration.py"])   

def login():
    from subprocess import call
    call(["python", "login.py"])   

def window():
    root.destroy()



def help_page():
    # Create a new Help window
    help_win = tk.Toplevel(root)
    help_win.title("Help - Air Handwriting")
    help_win.geometry("800x600")
    help_win.configure(bg="lightyellow")

    lbl = tk.Label(help_win, text="Air Handwriting - Help & Information",
                   font=("Times", 20, "bold"), bg="black", fg="white")
    lbl.pack(fill=X)

    # Create a canvas and scrollbar for scrolling
    canvas = tk.Canvas(help_win, bg="lightyellow")
    scrollbar = tk.Scrollbar(help_win, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg="lightyellow")

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    text_info = """\n
🖋️ About Air Handwriting:
----------------------------------
Air Handwriting is an innovative technology that allows 
you to write letters in the air using hand gestures. 
The system captures these movements and converts them 
into digital text in real time.

👉 Key Features:
1. Touchless writing (no pen or paper required).
2. Real-time recognition using computer vision.
3. Secure user system with Registration & Login.
4. Ability to store handwritten data digitally.

👉 How to Use:
1. Click 'Login Now' to sign in with your credentials.
2. Click 'Register' to create a new account.
3. Use your hand to draw characters/letters in the air.
   The system will capture and recognize your writing.
4. Click 'Exit' to safely close the application.

⚡ Key Instructions for Running Air Handwriting Code:
-----------------------------------------------------
1. Stand in front of the camera.
2. Show ONLY your index finger (first finger) clearly to the camera.
3. Once your finger is detected properly, press the 'D' key on your keyboard.
4. Now you can start drawing characters in the air using your finger.
5. The system will capture your gestures and convert them into digital text.

✍️ Wire Writing Information:
-----------------------------------------------------
Wire writing is an additional feature that allows users 
to practice air-drawing in a continuous manner. 
Instead of single characters, you can form words and 
sentences in the air. The system then processes these 
wire-like traces and converts them into structured 
digital handwriting.  

This feature is useful for:
- Practicing cursive or joined writing in the air.
- Writing full words instead of just characters.
- Improving recognition accuracy by drawing letters 
  in a continuous flow.

----------------------------------
📧 Contact Support:
For further assistance, please contact 
admin@airhandwriting.com
    """

    info_lbl = tk.Label(scroll_frame, text=text_info, font=("Times", 14),
                        justify=LEFT, bg="lightyellow", anchor="w")
    info_lbl.pack(padx=20, pady=20, anchor="w")

    close_btn = tk.Button(scroll_frame, text="Close", command=help_win.destroy,
                          width=15, height=2, bg="red", fg="white",
                          font=("Times", 12, "bold"))
    close_btn.pack(pady=20)

#++++++++++++++++++++++++++++++++++++++++++++
#####For background Image
image2 = Image.open('A5.jpg')
image2 = image2.resize((w,h), Image.LANCZOS)
background_image=ImageTk.PhotoImage(image2)

background_label = tk.Label(root, image=background_image)
background_label.image = background_image
background_label.place(x=0, y=0) 

lbl = tk.Label(root, text="AEROText", font=('times', 40,' bold '), 
               height=2, width=50,bg="BLACK",fg="white")
lbl.place(x=0, y=0)

framed = tk.LabelFrame(root, text=" --WELCOME-- ", width=400, height=400, bd=5, 
                       font=('times', 14, ' bold '),bg="GRAY")
framed.place(x=900, y=300)

# Buttons
button1 = tk.Button(framed, text='Login Now',width=15,height=2,bd=5,
                    bg='dark blue',font=('times', 15, ' bold '),fg='white',
                    command=login)
button1.place(x=100,y=20)

button2 = tk.Button(framed, text='Register',width=15,height=2,bd=5,
                    bg='dark blue',font=('times', 15, ' bold '),fg='white',
                    command=reg)
button2.place(x=100,y=100)

exit_btn = tk.Button(framed, text="Exit", command=window, width=15, height=2, bd=5,
                     font=('times', 15, ' bold '),bg="red",fg="white")
exit_btn.place(x=100, y=180)

# 🔹 Help Button
help_btn = tk.Button(framed, text="Help", command=help_page, width=15, height=2, bd=5,
                     font=('times', 15, ' bold '),bg="green",fg="white")
help_btn.place(x=100, y=260)

root.mainloop()
