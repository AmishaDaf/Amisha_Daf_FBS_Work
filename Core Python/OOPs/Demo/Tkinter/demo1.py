import tkinter as tk
root = tk.Tk()
root.title('This is GUI application')
root.geometry('500x600')
# tk.Label(root,text = 'This is Label', font = ('Comic Sans MS', 20,'bold'), bg='Yellow', fg='Blue').pack()
# tk.Label(root,text = 'Left', font = ('Comic Sans MS', 18,'bold'), bg='Yellow', fg='Blue').pack(side='left')
# tk.Label(root,text = 'Right', font = ('Comic Sans MS', 18,'bold'), bg='Yellow', fg='Blue').pack(side='right')

# def demo():
#     print('I am in Demo')
# btn = tk.Button(root,text='Click here', command=demo, bg='Yellow', fg='Red')
# btn.pack()

# I grid and pack use inside same program :- 
# _tkinter.TclError: cannot use geometry manager "grid" inside ".": pack is already managing its content windows


# tk.Label(root,text='Enter something').grid(row=0,column=1)
# entry = tk.Entry(root)
# entry.grid(row=0,column=2)
# l1=tk.Label(root,font=('ComicSans MS', 18, 'bold'), bg='Yellow', fg='Blue')
# l1.grid(row=2, column=2)
# def showdata():
#     data=entry.get()
#     l1.config(text='WelCome to FBS '+data)
# b = tk.Button(root,text = 'Submit', command=showdata)
# b.grid(row=1, column=1)



# py=tk.IntVar()
# check = tk.Checkbutton(root,text='Python', variable=py)
# check.pack()
# def show():
#     print(py.get())
# tk.Button(root,text='Submit', command=show).pack()


from tkinter import ttk
progress = ttk.Progressbar(root,orient='horizontal', length=200, mode= 'determinate', maximum=100)
progress.pack()

root.mainloop()