from tkinter import*

root=Tk()
root.geometry('300x200')
root.config(bg='light blue')
label1=Label(root,text='Username',bg='light blue',fg='black')
label1.place(x=50,y=50)
label2=Label(root,text='Password',bg='light blue',fg='black')
label2.place(x=50,y=75)
entry1=Entry(root,width=25)
entry1.place(x=110,y=50)
entry2=Entry(root,width=25,show='*')
entry2.place(x=110,y=75)
button=Button(root,text='Submit',font=('Times New Roman',10,'bold'),width=5,command=root.destroy)
button.place(x=50,y=100)

root.mainloop()