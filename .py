from tkinter import*
window=Tk()

window.title("sommation de deux nombre")
window.geometry("800x800")
window.configure(bg="#E3F2FD")
frame = Frame(window)
frame.pack(expand=True)
label1=Label(frame,text="Entrer Num 1: ",fg="blue")
label1.grid(column=0,row=0,sticky='w')

label2=Label(frame,text="Entrer Num 2: ",fg="blue")
label2.grid(column=0,row=1,sticky='w')

label3=Label(frame,text="the sum is : ",fg="blue")
label3.grid(column=0,row=2)
v1=IntVar()
entree1=Entry(frame,textvariable=v1,width=80)
entree1.focus_set()
entree1.grid(column=1,row=0)
v2=IntVar()
entree2=Entry(frame,textvariable=v2,width=80)
entree2.focus_set()
entree2.grid(column=1,row=1)
v3=IntVar()
entree3=Entry(frame,textvariable=v3,width=80)
entree3.focus_set()
entree3.grid(column=1,row=2)

def calcul():
    v=v1.get()+v2.get()
    v3.set(v)
bouton2=Button(frame,text="show",command=calcul, bg="green")
bouton2.grid(column=1,row=3)
bouton1=Button(frame,text="Quit",command=window.destroy, bg="red")
bouton1.grid(column=0,row=3)

window.mainloop()
