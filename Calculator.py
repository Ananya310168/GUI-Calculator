from tkinter import *
root=Tk()
def click(text):
    current=scvalue.get()
    if text =="=":
         try:
           value= eval(scvalue.get())
           scvalue.set(value)
         except:
          
          scvalue.set("Error")
         
    elif text=="C":
        scvalue.set("")
    elif text=="⌫":
        scvalue.set(current[:-1])
    else:
     scvalue.set(scvalue.get() + text)
     

root.geometry("600x900")
root.title("Calculater")
root.configure(bg="#1e1e1e")



#root.wm_iconbitmap("1.ico")


scvalue=StringVar()
scvalue.set("")
screen=Entry(root,textvariable=scvalue,font=("Segoe UI", 35,"bold"),insertbackground="white",justify=RIGHT,bd=0)
screen.pack(fill=X,ipadx=8,pady=10,padx=10)

def create_button(frame,text,bg_color):
       Button(frame,text=text,font="lucida 20 bold",bg=bg_color,
             fg="black",bd=0,relief=FLAT,command=lambda t=text:click(t)).pack(side=LEFT,padx=5,pady=5,
        expand=True,fill="both")

buttons=[
["9","8","7","+"],
["6","5","4","-"],
["3","2","1","*"],
["0",".","%","/"],
["C","=","⌫"]
]

for row in buttons:
   frame=Frame(root,bg="#1e1e1e")
   frame.pack(expand=True,fill="both",padx=10)
   for text in row:
    if text in "+-*/%":
       create_button(frame,text,"#dfe6e9")
    elif text=="=":
          create_button(frame,text,"#74b9ff")
    elif text in["C","⌫"]:
        create_button(frame,text,"#fab1a0")
    else:
        create_button(frame,text,"#ffffff")
root.mainloop()