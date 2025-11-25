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

button = tk.Button(panel, text = "here", padx = 10, pady =10)
button.grid(row=10, column=2)

"""
button2 = tk.Button(panel, text = "second")
button2.grid(row=0, column=1)
"""

panel.mainloop()