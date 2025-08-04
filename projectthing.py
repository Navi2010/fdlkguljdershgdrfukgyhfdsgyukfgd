from tkinter import *
window = Tk()
window.title('length converter')
window.geometry('500x300+550+355')
def lengthconv():
    cm = float(e2_value.get())*2.54

    t1.delete('1.0', END)
    t1.insert(END, cm)

e1 = Label(window, text = 'enter length in inches', bg = 'lightblue')
e2_value = StringVar()
e2 = Entry(window, textvariable = e2_value)
e5 = Label(window, text = 'cm', bg = 'navy')
t1 = Text(window, height = 1, width = 15)
b1 = Button(window, text = 'convert', command = lengthconv, bg = 'lightskyblue', fg = 'white')
e1.grid(row = 0, column = 0, padx = 10, pady = 10)
e2.grid(row = 0, column = 1, padx = 10, pady = 10)
e5.grid(row = 3, column = 0, padx = 10, pady = 10)
t1.grid(row = 3, column = 1, padx = 10, pady = 10)
b1.grid(row = 1, column = 1, padx = 10, pady = 10)

exit_button = Button(window, text = 'exit', command = window.destroy, bg = 'red', fg = 'pink')
exit_button.place(x = 450, y = 255)