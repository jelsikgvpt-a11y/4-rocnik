import tkinter as tk
import datetime
win = tk.Tk()
win.title('Digitalne hodinky')
canvas = tk.Canvas(win, height = 500, width = 500, bg = 'white')
canvas.pack()

class Palicka:
    def __init__(self, canvas, x, y, dx, dy, color):
        self.id = canvas.create_rectangle(x, y, x + dx, y + dy, fill=color)
        self.canvas = canvas
        self.visible = True
    
    def on(self):
        self.canvas.itemconfig(self.id, state = 'normal')
        self.visible = True

    def off(self):
        self.canvas.itemconfig(self.id, state = 'hidden')
        self.visible = False

class Segment:
    def __init__(self,canvas,x,y,s,b,color):
        self.sticks = []
        self.sticks.append(Palicka(canvas, x+s,y,b,s,color))
        self.sticks.append(Palicka(canvas, x+s+b,y+s,s,b,color))
        self.sticks.append(Palicka(canvas, x+s,y+s+b,b,s,color))
        self.sticks.append(Palicka(canvas, x,y+s,s,b,color))
        self.sticks.append(Palicka(canvas, x+s+b,y+s+b+s,s,b,color))
        self.sticks.append(Palicka(canvas, x+s,y+s+s+b+b,b,s,color))
        self.sticks.append(Palicka(canvas, x,y+s+b+s,s,b,color))
        self.canvas = canvas
        corners = [
            (0, 1, x+s+b, y+s, -1, 1),
            (0, 3, x+s, y+s, 1, 1),
            (2, 1, x+s+b, y+s+b, -1, -1),
            (2, 3, x+s, y+s+b, 1, -1),
            (2, 4, x+s+b, y+2*s+b, -1, 1),
            (2, 6, x+s, y+2*s+b, 1, 1),
            (5, 4, x+s+b, y+2*s+2*b, -1, -1),
            (5, 6, x+s, y+2*s+2*b, 1, -1),
        ]
        self.corners = []
        for first, second, cx, cy, hside, vside in corners:
            corner = canvas.create_polygon(
                cx, cy,
                cx, cy - vside * s,
                cx - hside * s, cy,
                fill=color, outline=color, state='hidden'
            )
            self.corners.append((corner, first, second))

    def showall(self):
        for s in self.sticks:
            s.on()
    def hideall(self):
        for s in self.sticks:
            s.off()

    def show(self,number):
        if number == 0:
            self.showall()
            self.sticks[2].off()
        elif number == 1:
            self.hideall()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 2:
            self.showall()
            self.sticks[4].off()
            self.sticks[3].off()
        elif number == 3:
            self.showall()
            self.sticks[3].off()
            self.sticks[6].off()
        elif number == 4:
            self.hideall()
            self.sticks[2].on()
            self.sticks[4].on()
            self.sticks[3].on()
            self.sticks[1].on()
        elif number == 5:
            self.showall()
            self.sticks[1].off()
            self.sticks[6].off()
        elif number == 6:
            self.showall()
            self.sticks[1].off()
        elif number == 7:
            self.hideall()
            self.sticks[0].on()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 8:
            self.showall()
        elif number == 9:
            self.showall()
            self.sticks[6].off()

        for corner, first, second in self.corners:
            state = 'normal' if self.sticks[first].visible and self.sticks[second].visible else 'hidden'
            self.canvas.itemconfig(corner, state=state)

segmenty = []
for i in range(6):
    segment = Segment(canvas, 25 + (i * 78), 205, 10, 30, "green")
    segmenty.append(segment)

def update():
    cas = datetime.datetime.now()
    hodiny = cas.hour
    minuty = cas.minute
    sekundy = cas.second
    cas = str(hodiny).zfill(2) + str(minuty).zfill(2) + str(sekundy).zfill(2)

    for i in range(len(segmenty)):
        cislo = int(cas[i])
        segmenty[i].show(cislo)

    win.after(1000, update)

update()
win.mainloop()

