import tkinter
main_window = tkinter.Tk()
label = tkinter.Label(main_window,text='Hello World')
btn = tkinter.Button(main_window,text="click me")

btn.pack()
label.pack()
main_window.mainloop()
