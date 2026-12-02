import tkinter as tk
import random

win = tk.Tk()
win.title("Kocky")
canvas = tk.Canvas(win, height=400, width=900, bg="white")
canvas.pack()


class Dot:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.id = canvas.create_oval(x - 8, y - 8, x + 8, y + 8, fill='black')

    def on(self):
        self.canvas.itemconfig(self.id, state='normal')

    def off(self):
        self.canvas.itemconfig(self.id, state='hidden')


class Die:
    def __init__(self, canvas, x, y):
        canvas.create_rectangle(x, y, x + 80, y + 80, width=3)
        self.dots = []
        # 0 . 1
        # 2 3 4
        # 5 . 6
        self.dots.append(Dot(canvas, x + 20, y + 20))
        self.dots.append(Dot(canvas, x + 60, y + 20))
        self.dots.append(Dot(canvas, x + 20, y + 40))
        self.dots.append(Dot(canvas, x + 40, y + 40))
        self.dots.append(Dot(canvas, x + 60, y + 40))
        self.dots.append(Dot(canvas, x + 20, y + 60))
        self.dots.append(Dot(canvas, x + 60, y + 60))
        self.canvas = canvas
        self.value = 1
        self.show(1)

    def showall(self):
        for d in self.dots:
            d.on()

    def hideall(self):
        for d in self.dots:
            d.off()

    def show(self, number):
        self.value = number
        if number == 1:
            self.hideall()
            self.dots[3].on()
        elif number == 2:
            self.hideall()
            self.dots[0].on()
            self.dots[6].on()
        elif number == 3:
            self.hideall()
            self.dots[0].on()
            self.dots[3].on()
            self.dots[6].on()
        elif number == 4:
            self.showall()
            self.dots[2].off()
            self.dots[3].off()
            self.dots[4].off()
        elif number == 5:
            self.showall()
            self.dots[2].off()
            self.dots[4].off()
        elif number == 6:
            self.showall()
            self.dots[3].off()

    def roll(self):
        self.show(random.randint(1, 6))


class DiceCup:
    def __init__(self, canvas, x, y, n):
        self.canvas = canvas
        self.dice = []
        for i in range(n):
            self.dice.append(Die(canvas, x + i * 100, y))
        self.text = canvas.create_text(x, y + 110, anchor='w', font=("Arial", 18), text="Sucet: 0")
        self.rolling = False
        self.count = 0

    def total(self):
        s = 0
        for d in self.dice:
            s += d.value
        return s

    def roll(self):
        if self.rolling:
            return
        self.rolling = True
        self.count = 0
        self.animate()

    def animate(self):
        for d in self.dice:
            d.roll()
        self.count += 1
        if self.count < 10:
            self.canvas.after(80, self.animate)
        else:
            self.rolling = False
            self.canvas.itemconfig(self.text, text="Sucet: " + str(self.total()))


class Game:
    def __init__(self, canvas):
        self.canvas = canvas
        self.cup1 = DiceCup(canvas, 30, 50, 3)
        self.cup2 = DiceCup(canvas, 500, 50, 3)
        self.skore1 = 0
        self.skore2 = 0
        self.info = canvas.create_text(450, 280, font=("Arial", 18), text="Skore 0 : 0")
        tk.Button(win, text="Hod", font=("Arial", 16), command=self.hod).pack()

    def hod(self):
        if self.cup1.rolling or self.cup2.rolling:
            return
        self.cup1.roll()
        self.cup2.roll()
        self.canvas.after(1000, self.vyhodnot)

    def vyhodnot(self):
        if self.cup1.total() > self.cup2.total():
            self.skore1 += 1
        elif self.cup2.total() > self.cup1.total():
            self.skore2 += 1
        self.canvas.itemconfig(self.info, text="Skore " + str(self.skore1) + " : " + str(self.skore2))


g = Game(canvas)
win.mainloop()