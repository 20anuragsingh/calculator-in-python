import tkinter as tk
from tkinter import ttk 



#creating a new window 
root=tk.Tk()

root.title("calculator")
root.geometry("350x500")
root.resizable(False,False)

display_var=tk.StringVar()

display=tk.Entry(root, 
                textvariable=display_var,
                font=("Arial", 24),
                justify="right",
                bd=10
                )


def clear_display():
    display_var.set("")

def calculate():
    try:
        result=eval(display_var.get())
        display_var.set(result)
    except:
        display_var.set("error")



display.pack(fill="both", padx=10, pady=10,ipady=15)

button_frame=tk.Frame(root)
button_frame.pack()

btn7 = tk.Button(button_frame, text="7", font=("Arial", 18),
                 command=lambda: button_click(7))
btn7.grid(row=0, column=0, padx=5, pady=5)

btn8 = tk.Button(button_frame, text="8", font=("Arial", 18),
                 command=lambda: button_click(8))
btn8.grid(row=0, column=1, padx=5, pady=5)

btn9 = tk.Button(button_frame, text="9", font=("Arial", 18),
                 command=lambda: button_click(9))
btn9.grid(row=0, column=2, padx=5, pady=5)

btn4 = tk.Button(button_frame, text="4", font=("Arial", 18),
                 command=lambda: button_click(4))
btn4.grid(row=1, column=0, padx=5, pady=5)

btn5 = tk.Button(button_frame, text="5", font=("Arial", 18),
                 command=lambda: button_click(5))
btn5.grid(row=1, column=1, padx=5, pady=5)

btn6 = tk.Button(button_frame, text="6", font=("Arial", 18),
                 command=lambda: button_click(6))
btn6.grid(row=1, column=2, padx=5, pady=5)

btn1 = tk.Button(button_frame, text="1", font=("Arial", 18),
                 command=lambda: button_click(1))
btn1.grid(row=2, column=0, padx=5, pady=5)

btn2 = tk.Button(button_frame, text="2", font=("Arial", 18),
                 command=lambda: button_click(2))
btn2.grid(row=2, column=1, padx=5, pady=5)

btn3 = tk.Button(button_frame, text="3", font=("Arial", 18),
                 command=lambda: button_click(3))
btn3.grid(row=2, column=2, padx=5, pady=5)

btn0 = tk.Button(button_frame, text="0", font=("Arial", 18),
                 command=lambda: button_click(0))
btn0.grid(row=3, column=1, padx=5, pady=5)

btn_add = tk.Button(button_frame, text="+", font=("Arial", 18),
                    command=lambda: button_click("+"))
btn_add.grid(row=0, column=3, padx=5, pady=5)

btn_sub = tk.Button(button_frame, text="-", font=("Arial", 18),
                    command=lambda: button_click("-"))
btn_sub.grid(row=1, column=3, padx=5, pady=5)

btn_mul = tk.Button(button_frame, text="*", font=("Arial", 18),
                    command=lambda: button_click("*"))
btn_mul.grid(row=2, column=3, padx=5, pady=5)

btn_div = tk.Button(button_frame, text="/", font=("Arial", 18),
                    command=lambda: button_click("/"))
btn_div.grid(row=3, column=3, padx=5, pady=5)

btn_clear = tk.Button(button_frame, text="C", font=("Arial", 18),
                      command=clear_display)

btn_clear.grid(row=3, column=0, padx=5, pady=5)
btn_equal = tk.Button(button_frame, text="=", font=("Arial", 18),
                      command=calculate)

btn_equal.grid(row=3, column=2, padx=5, pady=5)






def button_click(number):
    current=display_var.get()
    display_var.set(current+str(number))
root.mainloop()
