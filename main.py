import tkinter as tk

panel = tk.Tk()
panel.title("Minha Calculadora")

panelWidth = 400
panelHeight = 550

widthScale = panel.winfo_screenwidth()
heightScale = panel.winfo_screenheight()

positionX = int((widthScale / 2) - (panelWidth / 2))
positionY = int((heightScale / 2) - (panelHeight / 2))

panel.geometry(f'{panelWidth}x{panelHeight}+{positionX}+{positionY}')

panel.resizable(False, False)

buttonC = tk.Button(panel, text = "C", padx = 30, pady =20)
buttonC.grid(row=9, column=2)
buttonC.place(x=38, y = 120)

"""
button2 = tk.Button(panel, text = "second")
button2.grid(row=0, column=1)
"""



buttonRaiz = tk.Button(panel, text = "√", padx = 30, pady =20)
buttonRaiz.grid(row=9, column=2)
buttonRaiz.place(x=118, y = 120)

buttonEqual = tk.Button(panel, text = "=", padx = 30, pady =20)
buttonEqual.grid(row=9, column=2)
buttonEqual.place(x=198, y = 120)

buttonPlus = tk.Button(panel, text = "+", padx = 30, pady =20)
buttonPlus.grid(row=9, column=2)
buttonPlus.place(x=278, y = 120)

buttonSeven = tk.Button(panel, text = "7", padx = 30, pady =20)
buttonSeven.grid(row=9, column=2)
buttonSeven.place(x=38, y = 190)

buttonEight = tk.Button(panel, text = "8", padx = 30, pady =20)
buttonEight.grid(row=9, column=2)
buttonEight.place(x=118, y = 190)

buttonNine = tk.Button(panel, text = "9", padx = 30, pady =20)
buttonNine.grid(row=9, column=2)
buttonNine.place(x=198, y = 190)

buttonMinus = tk.Button(panel, text = "-", padx = 30, pady =20)
buttonMinus.grid(row=9, column=2)
buttonMinus.place(x=278, y = 190)

buttonFour = tk.Button(panel, text = "4", padx = 30, pady =20)
buttonFour.grid(row=9, column=2)
buttonFour.place(x=38, y = 260)

buttonFive = tk.Button(panel, text = "5", padx = 30, pady =20)
buttonFive.grid(row=9, column=2)
buttonFive.place(x=118, y = 260)

buttonNine = tk.Button(panel, text = "6", padx = 30, pady =20)
buttonNine.grid(row=9, column=2)
buttonNine.place(x=198, y = 260)

buttonMinus = tk.Button(panel, text = "-", padx = 30, pady =20)
buttonMinus.grid(row=9, column=2)
buttonMinus.place(x=278, y = 190)

panel.mainloop()