from tkinter import*
from tkinter.ttk import*
window = Tk()
window.title("Party Planner")
window.configure(bg="hot pink")
window.geometry("440x300")

def deleting():
    index= lists.curselection()
    if index:
        lists.delete(index)

def adding():
    lists.insert(END,enter.get())
    enter.delete(0,END)


add = Button(window,text= "Add Guest",command= adding)
enter = Entry(window)
delete = Button(window,text= "Remove Selected",command= deleting)
frame = Frame(window)
scroll= Scrollbar(frame,orient="vertical")
lists = Listbox(frame,width= 70, yscrollcommand=scroll.set, bg="light pink",fg="purple")
for i in range(1,1):
    lists.insert(END,"NAME"+str(i))
frame.grid(row=3,column=1)
scroll.config(command=lists.yview)
lists.grid(row=3,column=1)
scroll.grid(row=3,column=2)
add.grid(row=0,column=1)
enter.grid(row=1,column=1)
delete.grid(row=2,column=1)

window.mainloop()