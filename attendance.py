import tkinter as tk
from tkinter import *
import os, cv2
import shutil
import csv
import numpy as np
from PIL import ImageTk, Image
import pandas as pd
import datetime
import time
import tkinter.font as font
import pyttsx3

# project modules
import show_attendance
import takeImage
import trainImage
import automaticAttedance

def text_to_speech(user_text):
    engine = pyttsx3.init()
    engine.say(user_text)
    engine.runAndWait()

# Paths
haarcasecade_path = "C:/sem 1/Attendance-Management-system-using-face-recognition-master/haarcascade_frontalface_default.xml"
trainimagelabel_path = "C:/sem 1/Attendance-Management-system-using-face-recognition-master/TrainingImageLabel/Trainner.yml"
trainimage_path = "/TrainingImage"
if not os.path.exists(trainimage_path):
    os.makedirs(trainimage_path)

window = Tk()
window.title("Face Recognizer System")
window.geometry("1366x768")

# Background Image
bg_image = Image.open("C:/sem 1/Attendance-Management-system-using-face-recognition-master/UI_Image/f_bg.jpg")
bg_image = bg_image.resize((1366, 768), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)
bg_label = Label(window, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def del_sc1():
    sc1.destroy()

def err_screen():
    global sc1
    sc1 = tk.Tk()
    sc1.geometry("400x110")
    sc1.title("Warning!!")
    sc1.configure(background="#1c1c1c")
    sc1.resizable(0, 0)
    tk.Label(sc1, text="Enrollment & Name required!!!", fg="yellow", bg="#1c1c1c", font=("Verdana", 16, "bold")).pack()
    tk.Button(sc1, text="OK", command=del_sc1, fg="yellow", bg="#333333", width=9, bd=0, highlightthickness=0, font=("Verdana", 16, "bold")).place(x=110, y=50)

def testVal(inStr, acttyp):
    if acttyp == "1":
        if not inStr.isdigit():
            return False
    return True

# Header Section
titl = tk.Label(window, bg="#1c1c1c", relief=RIDGE, bd=10, font=("Verdana", 30, "bold"))
titl.pack(fill=X)

logo = Image.open("C:/sem 1/Attendance-Management-system-using-face-recognition-master/UI_Image/0001.png")
logo = logo.resize((50, 47), Image.LANCZOS)
logo1 = ImageTk.PhotoImage(logo)
l1 = tk.Label(window, image=logo1, bg="#1c1c1c")
l1.place(x=470, y=10)

titl_txt = tk.Label(window, text="Face Recognition System", bg="#1c1c1c", fg="yellow", font=("Verdana", 27, "bold"))
titl_txt.place(x=525, y=12)

# Icons
ri = Image.open("C:/sem 1/Attendance-Management-system-using-face-recognition-master/UI_Image/register.png")
r_img = ImageTk.PhotoImage(ri)
Label(window, image=r_img, bg="black", bd=0).place(x=100, y=270)

ai = Image.open("C:/sem 1/Attendance-Management-system-using-face-recognition-master/UI_Image/attendance.png")
a_img = ImageTk.PhotoImage(ai)
Label(window, image=a_img, bg="black", bd=0).place(x=980, y=270)

vi = Image.open("C:/sem 1/Attendance-Management-system-using-face-recognition-master/UI_Image/verifyy.png")
v_img = ImageTk.PhotoImage(vi)
Label(window, image=v_img, bg="black", bd=0).place(x=600, y=270)

def TakeImageUI():
    ImageUI = Tk()
    ImageUI.title("Register Student")
    ImageUI.geometry("780x480")
    ImageUI.configure(background="#1c1c1c")
    
    tk.Label(ImageUI, text="Register Your Face", bg="#1c1c1c", fg="green", font=("Verdana", 30, "bold")).pack(fill=X, pady=10)

    # Input Fields
    tk.Label(ImageUI, text="Enrollment No", bg="#1c1c1c", fg="yellow", font=("Verdana", 14)).place(x=120, y=130)
    txt1 = tk.Entry(ImageUI, width=17, bd=0, bg="#333333", fg="yellow", font=("Verdana", 18, "bold"))
    txt1.place(x=280, y=130)
    
    tk.Label(ImageUI, text="Name", bg="#1c1c1c", fg="yellow", font=("Verdana", 14)).place(x=120, y=200)
    txt2 = tk.Entry(ImageUI, width=17, bd=0, bg="#333333", fg="yellow", font=("Verdana", 18, "bold"))
    txt2.place(x=280, y=200)

    message = tk.Label(ImageUI, text="", width=30, bg="#1c1c1c", fg="yellow", font=("Verdana", 12))
    message.place(x=280, y=270)

    def take_image():
        takeImage.TakeImage(txt1.get(), txt2.get(), haarcasecade_path, trainimage_path, message, err_screen, text_to_speech)
    
    def train_image():
        trainImage.TrainImage(haarcasecade_path, trainimage_path, trainimagelabel_path, message, text_to_speech)

    # Sub-window Buttons
    tk.Button(ImageUI, text="Take Image", command=take_image, bd=0, highlightthickness=0, bg="#333333", fg="yellow", font=("Verdana", 14, "bold"), height=2, width=12).place(x=150, y=350)
    tk.Button(ImageUI, text="Train Image", command=train_image, bd=0, highlightthickness=0, bg="#333333", fg="yellow", font=("Verdana", 14, "bold"), height=2, width=12).place(x=400, y=350)

# Main Window Buttons (Rectangle removed via bd=0 and highlightthickness=0)
r = tk.Button(
    window, 
    text="Register Student", 
    command=TakeImageUI, 
    bd=0, 
    highlightthickness=0, 
    font=("Verdana", 16), 
    bg="black", 
    fg="yellow", 
    activebackground="#1c1c1c", 
    activeforeground="white",
    height=2, 
    width=17
)
r.place(x=100, y=520)

r2 = tk.Button(
    window, 
    text="Take Attendance", 
    command=lambda: automaticAttedance.subjectChoose(text_to_speech), 
    bd=0, 
    highlightthickness=0, 
    font=("Verdana", 16), 
    bg="black", 
    fg="yellow", 
    activebackground="#1c1c1c", 
    activeforeground="white",
    height=2, 
    width=17
)
r2.place(x=600, y=520)

r3 = tk.Button(
    window, 
    text="View Attendance", 
    command=lambda: show_attendance.subjectchoose(text_to_speech), 
    bd=0, 
    highlightthickness=0, 
    font=("Verdana", 16), 
    bg="black", 
    fg="yellow", 
    activebackground="#1c1c1c", 
    activeforeground="white",
    height=2, 
    width=17
)
r3.place(x=1000, y=520)

r4 = tk.Button(
    window, 
    text="EXIT", 
    command=quit, 
    bd=0, 
    highlightthickness=0, 
    font=("Verdana", 16), 
    bg="black", 
    fg="yellow", 
    activebackground="red", 
    height=2, 
    width=17
)
r4.place(x=600, y=660)

window.mainloop()