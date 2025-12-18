import tkinter as tk
import math

# globala variabler
siffra = ""
sparadsiffra = ""
sparadmetod = ""

# funktioner
def siffrafunc(nummer):
    global siffra
    global sparadsiffra
    if "." not in siffra or nummer != ".":
        siffra += str(nummer)
        ResultText.config(state="normal")
        ResultText.delete("1.0", tk.END)
        ResultText.insert("1.0", siffra)
        ResultText.config(state="disabled")

def räknesätt(metod):
    global siffra
    global sparadsiffra
    global sparadmetod
    if sparadsiffra == "" and siffra != "" and metod != "=":
        sparadsiffra = siffra
        siffra = ""
        ResultText.config(state="normal")
        ResultText.delete("1.0", tk.END)
        ResultText.insert("1.0", siffra)
        ResultText.config(state="disabled")
        if metod != "=":    
            sparadmetod = metod
    elif sparadsiffra != "" and siffra != "":
        siffra = float(siffra)
        sparadsiffra = float(sparadsiffra)
        if sparadmetod == "+":
            siffra += sparadsiffra
        elif sparadmetod == "-":
            siffra = sparadsiffra - siffra
        elif sparadmetod == "*":
            siffra = sparadsiffra * siffra
        elif sparadmetod == "/":
            siffra = sparadsiffra / siffra
        elif sparadmetod == "square":
            siffra = pow(sparadsiffra, siffra)
        elif sparadmetod == "sqrt":
            siffra = pow(siffra, 1/sparadsiffra)
        if metod != "=":
            sparadmetod = metod
        siffra = str(siffra)
        sparadsiffra = ""
        ResultText.config(state="normal")
        ResultText.delete("1.0", tk.END)
        ResultText.insert("1.0", siffra)
        ResultText.config(state="disabled")

def clear():
    global siffra
    global sparadsiffra
    siffra = ""
    sparadsiffra = ""
    ResultText.config(state="normal")
    ResultText.delete("1.0", tk.END)
    ResultText.insert("1.0", "0")
    ResultText.config(state="disabled")

# tkinter bas
window = tk.Tk()
window.geometry("320x480")
window.resizable(width=False, height=False)
window.title("miniräknare")

# display
ResultText = tk.Text(window, height= 3, width=40)
ResultText.grid(column=0, row=0, columnspan=4)
ResultText.insert("1.0", "0")
ResultText.config(state="disabled")

# siffror
button1 = tk.Button(window, text="1", height=5, width=10, command=lambda: siffrafunc(1))
button1.grid(column=0, row=1)
button2 = tk.Button(window, text="2", height=5, width=10, command=lambda: siffrafunc(2))
button2.grid(column=1, row=1)
button3 = tk.Button(window, text="3", height=5, width=10, command=lambda: siffrafunc(3))
button3.grid(column=2, row=1)
button4 = tk.Button(window, text="4", height=5, width=10, command=lambda: siffrafunc(4))
button4.grid(column=0, row=2)
button5 = tk.Button(window, text="5", height=5, width=10, command=lambda: siffrafunc(5))
button5.grid(column=1, row=2)
button6 = tk.Button(window, text="6", height=5, width=10, command=lambda: siffrafunc(6))
button6.grid(column=2, row=2)
button7 = tk.Button(window, text="7", height=5, width=10, command=lambda: siffrafunc(7))
button7.grid(column=0, row=3)
button8 = tk.Button(window, text="8", height=5, width=10, command=lambda: siffrafunc(8))
button8.grid(column=1, row=3)
button9 = tk.Button(window, text="9", height=5, width=10, command=lambda: siffrafunc(9))
button9.grid(column=2, row=3)
button0 = tk.Button(window, text="0", height=5, width=10, command=lambda: siffrafunc(0))
button0.grid(column=1, row=4)

# övriga knappar
buttondot = tk.Button(window, text=".", height=5, width=10, command=lambda: siffrafunc("."))
buttondot.grid(column=0, row=4)
buttonenter = tk.Button(window, text="=", height=5, width=10, command=lambda: räknesätt("="))
buttonenter.grid(column=2, row=4)
buttonplus = tk.Button(window, text="+", height=5, width=10, command=lambda: räknesätt("+"))
buttonplus.grid(column=3, row=1)
buttonminus = tk.Button(window, text="-", height=5, width=10, command=lambda: räknesätt("-"))
buttonminus.grid(column=3, row=2)
buttonmult = tk.Button(window, text="*", height=5, width=10, command=lambda: räknesätt("*"))
buttonmult.grid(column=3, row=3)
buttondelat = tk.Button(window, text="/", height=5, width=10, command=lambda: räknesätt("/"))
buttondelat.grid(column=3, row=4)
buttonclear = tk.Button(window, text="clear", height=5, width=21, command=lambda: clear())
buttonclear.grid(column=0, row=5, columnspan=2)
buttonsquare = tk.Button(window, text="pow", height=5, width=10, command=lambda: räknesätt("square"))
buttonsquare.grid(column=2, row=5)
buttonsqrt = tk.Button(window, text="root", height=5, width=10, command=lambda: räknesätt("sqrt"))
buttonsqrt.grid(column=3, row=5)

window.mainloop()