# import tkinter as tk
# # from tkinter import *
# from tkinter import messagebox as ms
# import sqlite3
# from PIL import Image, ImageTk
# import re



# window = tk.Tk()
# window.geometry("700x700")
# window.title("REGISTRATION FORM")
# window.configure(background="grey")

# Fullname = tk.StringVar()
# address = tk.StringVar()
# username = tk.StringVar()
# Email = tk.StringVar()
# Phoneno = tk.IntVar()
# var = tk.IntVar()
# age = tk.IntVar()
# password = tk.StringVar()
# password1 = tk.StringVar()
# policeno = tk.IntVar()


# # database code
# db = sqlite3.connect('evaluation.db')
# cursor = db.cursor()
# cursor.execute("CREATE TABLE IF NOT EXISTS admin_registration"
#                "(Fullname TEXT, address TEXT, username TEXT, Email TEXT, Phoneno TEXT,Gender TEXT,age TEXT , password TEXT)")
# db.commit()



# def password_check(passwd): 
# 	
# 	SpecialSym =['$', '@', '#', '%'] 
# 	val = True
# 	
# 	if len(passwd) < 6: 
# 		print('length should be at least 6') 
# 		val = False
# 		
# 	if len(passwd) > 20: 
# 		print('length should be not be greater than 8') 
# 		val = False
# 		
# 	if not any(char.isdigit() for char in passwd): 
# 		print('Password should have at least one numeral') 
# 		val = False
# 		
# 	if not any(char.isupper() for char in passwd): 
# 		print('Password should have at least one uppercase letter') 
# 		val = False
# 		
# 	if not any(char.islower() for char in passwd): 
# 		print('Password should have at least one lowercase letter') 
# 		val = False
# 		
# 	if not any(char in SpecialSym for char in passwd): 
# 		print('Password should have at least one of the symbols $@#') 
# 		val = False
# 	if val: 
# 		return val 

# def insert():
#     fname = Fullname.get()
#     addr = address.get()
#     un = username.get()
#     email = Email.get()
#     mobile = Phoneno.get()
#     gender = var.get()
#     time = age.get()
#     pwd = password.get()
#     cnpwd = password1.get()
#     with sqlite3.connect('evaluation.db') as db:
#         c = db.cursor()

#     # Find Existing username if any take proper action
#     find_user = ('SELECT * FROM admin_registration WHERE username = ?')
#     c.execute(find_user, [(username.get())])

#     # else:
#     #   ms.showinfo('Success!', 'Account Created Successfully !')

#     # to check mail
#     #regex = '^\w+([\.-]?\w+)*@\w+([\.-]?\w+)*(\.\w{2,3})+$'
#     regex='^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
#     if (re.search(regex, email)):
#         a = True
#     else:
#         a = False
#     # validation
#     if (fname.isdigit() or (fname == "")):
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "please enter valid name")
#     elif (addr == ""):
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "Please Enter Address")
#     elif (email == "") or (a == False):
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "Please Enter valid email")
#     elif((len(str(mobile)))<10 or len(str((mobile)))>10):
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "Please Enter 10 digit mobile number")
#     elif ((time > 100) or (time == 0)):
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "Please Enter valid age")
#     elif (c.fetchall()):
#         ms.showerror('Error!', 'Username Taken Try a Diffrent One.')
#     elif (pwd == ""):
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "Please Enter valid password")
#     elif (var == False):
#         ms.showinfo("Message", "Please Enter gender")
#     elif(pwd=="")or(password_check(pwd))!=True:
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "password must contain atleast 1 Uppercase letter,1 symbol,1 number")
#     elif (pwd != cnpwd):
#         ms.showerror("showerror", "Error")
#         ms.showinfo("Message", "Password Confirm password must be same")
#     else:
#         conn = sqlite3.connect('evaluation.db')
#         with conn:
#             cursor = conn.cursor()
#             cursor.execute(
#                 'INSERT INTO admin_registration(Fullname, address, username, Email, Phoneno, Gender, age , password) VALUES(?,?,?,?,?,?,?,?)',
#                 (fname, addr, un, email, mobile, gender, time, pwd))

#             conn.commit()
#             db.close()
#             ms.askquestion("askquestion", "Are you sure?")
#             ms.askokcancel("askokcancel", "Want to continue?")
#             ms.showinfo('Success!', 'Account Created Successfully !')
#             # window.destroy()
#             window.destroy()

# #####################################################################################################################################################
        
#             from subprocess import call
#             call(["python", "login.py"])

# #def register():
#  #    from subprocess import call
#   #   call(["python", "lecture_login.py"])


# # assign and define variable
# # def login():

# #####For background Image
# image2 = Image.open('A7.jpg')
# image2 = image2.resize((700, 700), Image.ANTIALIAS)

# background_image = ImageTk.PhotoImage(image2)

# background_label = tk.Label(window, image=background_image)

# background_label.image = background_image

# background_label.place(x=0, y=0)  # , relwidth=1, relheight=1)

# l1 = tk.Label(window, text="Registration Form", font=("Times new roman", 30, "bold"), bg="#192841", fg="white")
# l1.place(x=190, y=50)

# # that is for label1 registration

# l2 = tk.Label(window, text="Full Name :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l2.place(x=130, y=150)
# t1 = tk.Entry(window, textvar=Fullname, width=20, font=('', 15))
# t1.place(x=330, y=150)
# # that is for label 2 (full name)


# l3 = tk.Label(window, text="Address :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l3.place(x=130, y=200)
# t2 = tk.Entry(window, textvar=address, width=20, font=('', 15))
# t2.place(x=330, y=200)
# # that is for label 3(address)


# # that is for label 4(blood group)

# l5 = tk.Label(window, text="E-mail :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l5.place(x=130, y=250)
# t4 = tk.Entry(window, textvar=Email, width=20, font=('', 15))
# t4.place(x=330, y=250)
# # that is for email address

# l6 = tk.Label(window, text="Phone number :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l6.place(x=130, y=300)
# t5 = tk.Entry(window, textvar=Phoneno, width=20, font=('', 15))
# t5.place(x=330, y=300)
# # phone number
# l7 = tk.Label(window, text="Gender :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l7.place(x=130, y=350)
# # gender
# tk.Radiobutton(window, text="Male", padx=5, width=5, bg="snow", font=("bold", 15), variable=var, value=1).place(x=330,
#                                                                                                                 y=350)
# tk.Radiobutton(window, text="Female", padx=20, width=4, bg="snow", font=("bold", 15), variable=var, value=2).place(
#     x=440, y=350)

# l8 = tk.Label(window, text="Age :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l8.place(x=130, y=400)
# t6 = tk.Entry(window, textvar=age, width=20, font=('', 15))
# t6.place(x=330, y=400)

# l4 = tk.Label(window, text="User Name :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l4.place(x=130, y=450)
# t3 = tk.Entry(window, textvar=username, width=20, font=('', 15))
# t3.place(x=330, y=450)


# l9 = tk.Label(window, text="Password :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
# l9.place(x=130, y=500)
# t9 = tk.Entry(window, textvar=password, width=20, font=('', 15), show="*")
# t9.place(x=330, y=500)

# l10 = tk.Label(window, text="Confirm Password:", width=13, font=("Times new roman", 15, "bold"), bg="snow")
# l10.place(x=130, y=550)

# t10 = tk.Entry(window, textvar=password1, width=20, font=('', 15), show="*")
# t10.place(x=330, y=550)

# btn = tk.Button(window, text="Register", bg="#192841",font=("",20),fg="white", width=9, height=0, command = insert)
# btn.place(x=250, y=600)

# #btn = tk.Button(window, text="login", bg="#192841",font=("",20),fg="white", width=9, height=0, command=login)
# #btn.place(x=350, y=600)
# # tologin=tk.Button(window , text="Go To Login", bg ="dark green", fg = "white", width=15, height=2, command=login)
# # tologin.place(x=330, y=600)
# window.mainloop()


import tkinter as tk
from tkinter import messagebox as ms
import sqlite3
from PIL import Image, ImageTk
import re
import random
import smtplib

window = tk.Tk()
window.geometry("700x750")
window.title("REGISTRATION FORM")
window.configure(background="grey")

Fullname = tk.StringVar()
address = tk.StringVar()
username = tk.StringVar()
Email = tk.StringVar()
Phoneno = tk.IntVar()
var = tk.IntVar()
age = tk.IntVar()
password = tk.StringVar()
password1 = tk.StringVar()
otp_var = tk.StringVar()
generated_otp = None  # global OTP storage

# database code
db = sqlite3.connect('evaluation.db')
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS admin_registration"
               "(Fullname TEXT, address TEXT, username TEXT, Email TEXT, Phoneno TEXT,Gender TEXT,age TEXT , password TEXT)")
db.commit()


def password_check(passwd):
    SpecialSym = ['$', '@', '#', '%']
    val = True

    if len(passwd) < 6:
        val = False
    if len(passwd) > 20:
        val = False
    if not any(char.isdigit() for char in passwd):
        val = False
    if not any(char.isupper() for char in passwd):
        val = False
    if not any(char.islower() for char in passwd):
        val = False
    if not any(char in SpecialSym for char in passwd):
        val = False

    return val


def send_email(receiver_email, otp_code):
    try:
        sender_email = "gauri.sct@gmail.com"   # <-- change this
        sender_pass = "qjirbcupjvalsdsq"       # <-- change this (Gmail App Password)

        # SMTP test
        print("Connecting to Gmail SMTP...")
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        print("Logging in...")
        server.login(sender_email, sender_pass)
        print("Login successful. Sending OTP...")

        subject = "Your OTP Verification Code"
        body = f"Your OTP code is: {otp_code}"
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail(sender_email, receiver_email, msg)
        server.quit()
        print("OTP Email sent successfully.")
        return True
    except Exception as e:
        print("Email sending failed:", e)
        ms.showerror("Error", f"Failed to send OTP.\nDetails: {e}")
        return False


def insert():
    global generated_otp
    fname = Fullname.get()
    addr = address.get()
    un = username.get()
    email = Email.get()
    mobile = Phoneno.get()
    gender = var.get()
    time = age.get()
    pwd = password.get()
    cnpwd = password1.get()

    with sqlite3.connect('evaluation.db') as db:
        c = db.cursor()
    find_user = ('SELECT * FROM admin_registration WHERE username = ?')
    c.execute(find_user, [(username.get())])

    regex = '^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
    if (re.search(regex, email)):
        a = True
    else:
        a = False

    if (fname.isdigit() or (fname == "")):
        ms.showinfo("Message", "please enter valid name")
    elif (addr == ""):
        ms.showinfo("Message", "Please Enter Address")
    elif (email == "") or (a == False):
        ms.showinfo("Message", "Please Enter valid email")
    elif((len(str(mobile)))<10 or len(str((mobile)))>10):
        ms.showinfo("Message", "Please Enter 10 digit mobile number")
    elif ((time > 100) or (time == 0)):
        ms.showinfo("Message", "Please Enter valid age")
    elif (c.fetchall()):
        ms.showerror('Error!', 'Username Taken Try a Different One.')
    elif (pwd == "") or (password_check(pwd))!=True:
        ms.showinfo("Message", "Password must contain 1 Uppercase, 1 symbol, 1 number")
    elif (pwd != cnpwd):
        ms.showinfo("Message", "Password and Confirm password must be same")
    else:
        # Generate OTP
        generated_otp = str(random.randint(100000, 999999))
        if send_email(email, generated_otp):
            ms.showinfo("Success", f"OTP sent to {email}. Please check your inbox.")

            # show OTP entry box
            otp_label = tk.Label(window, text="Enter OTP:", width=12, font=("Times new roman", 15, "bold"), bg="snow")
            otp_label.place(x=130, y=600)
            otp_entry = tk.Entry(window, textvar=otp_var, width=20, font=('', 15))
            otp_entry.place(x=330, y=600)
            otp_btn = tk.Button(window, text="Submit OTP", bg="green", font=("", 15), fg="white",
                                command=lambda: verify_otp(fname, addr, un, email, mobile, gender, time, pwd))
            otp_btn.place(x=400, y=650)


def verify_otp(fname, addr, un, email, mobile, gender, time, pwd):
    global generated_otp
    entered_otp = otp_var.get()
    if entered_otp == generated_otp:
        conn = sqlite3.connect('evaluation.db')
        with conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO admin_registration(Fullname, address, username, Email, Phoneno, Gender, age , password) VALUES(?,?,?,?,?,?,?,?)',
                (fname, addr, un, email, mobile, gender, time, pwd))
            conn.commit()
            conn.close()
            ms.showinfo('Success!', 'Account Created Successfully! You can now login.')
            window.destroy()
            from subprocess import call
            call(["python", "login.py"])
    else:
        ms.showerror("Error", "Invalid OTP. Please try again.")


#####For background Image
image2 = Image.open('A7.jpg')
image2 = image2.resize((700, 750), Image.LANCZOS)
background_image = ImageTk.PhotoImage(image2)
background_label = tk.Label(window, image=background_image)
background_label.image = background_image
background_label.place(x=0, y=0)

l1 = tk.Label(window, text="Registration Form", font=("Times new roman", 30, "bold"), bg="#192841", fg="white")
l1.place(x=190, y=50)

l2 = tk.Label(window, text="Full Name :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l2.place(x=130, y=150)
t1 = tk.Entry(window, textvar=Fullname, width=20, font=('', 15))
t1.place(x=330, y=150)

l3 = tk.Label(window, text="Address :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l3.place(x=130, y=200)
t2 = tk.Entry(window, textvar=address, width=20, font=('', 15))
t2.place(x=330, y=200)

l5 = tk.Label(window, text="E-mail :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l5.place(x=130, y=250)
t4 = tk.Entry(window, textvar=Email, width=20, font=('', 15))
t4.place(x=330, y=250)

l6 = tk.Label(window, text="Phone number :", width=15, font=("Times new roman", 15, "bold"), bg="snow")
l6.place(x=100, y=300)
t5 = tk.Entry(window, textvar=Phoneno, width=20, font=('', 15))
t5.place(x=330, y=300)

l7 = tk.Label(window, text="Gender :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l7.place(x=130, y=350)
tk.Radiobutton(window, text="Male", padx=5, width=5, bg="snow", font=("bold", 15), variable=var, value=1).place(x=330,y=350)
tk.Radiobutton(window, text="Female", padx=20, width=4, bg="snow", font=("bold", 15), variable=var, value=2).place(x=440, y=350)

l8 = tk.Label(window, text="Age :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l8.place(x=130, y=400)
t6 = tk.Entry(window, textvar=age, width=20, font=('', 15))
t6.place(x=330, y=400)

l4 = tk.Label(window, text="User Name :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l4.place(x=130, y=450)
t3 = tk.Entry(window, textvar=username, width=20, font=('', 15))
t3.place(x=330, y=450)

l9 = tk.Label(window, text="Password :", width=12, font=("Times new roman", 15, "bold"), bg="snow")
l9.place(x=130, y=500)
t9 = tk.Entry(window, textvar=password, width=20, font=('', 15), show="*")
t9.place(x=330, y=500)

l10 = tk.Label(window, text="Confirm Password:", width=15, font=("Times new roman", 15, "bold"), bg="snow")
l10.place(x=100, y=550)
t10 = tk.Entry(window, textvar=password1, width=20, font=('', 15), show="*")
t10.place(x=330, y=550)

btn = tk.Button(window, text="Register", bg="#192841", font=("", 20), fg="white", width=9, height=0, command=insert)
btn.place(x=150, y=650)

window.mainloop()












