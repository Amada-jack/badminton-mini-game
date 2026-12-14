"""A small keyboard-controlled badminton arcade game."""
from dataclasses import dataclass
import random

WIDTH, HEIGHT = 640, 440
PADDLE_Y, PADDLE_WIDTH = 390, 100

@dataclass
class Game:
    paddle: float = 320
    x: float = 320
    y: float = 60
    vx: float = 3
    vy: float = 2
    score: int = 0
    lives: int = 3
    best_score: int = 0

    def restart(self):
        """Start a new rally while keeping this session's best score."""
        return Game(best_score=self.best_score)

    def move(self, direction):
        self.paddle = max(PADDLE_WIDTH / 2, min(WIDTH-PADDLE_WIDTH / 2, self.paddle+direction*7))

    def serve(self):
        self.x, self.y = WIDTH/2, 60
        self.vx = random.choice([-3, 3])
        self.vy = 2

    def step(self):
        if self.lives <= 0:
            return
        old_y = self.y
        self.x += self.vx
        self.y += self.vy
        self.vy += .045
        if self.x <= 10 or self.x >= WIDTH-10:
            self.x = max(10, min(WIDTH-10, self.x))
            self.vx *= -1
        if self.y < 10:
            self.y = 10
            self.vy = abs(self.vy)
        if self.vy > 0 and old_y <= PADDLE_Y-9 <= self.y and abs(self.x-self.paddle) <= PADDLE_WIDTH/2+9:
            self.score += 1
            self.best_score = max(self.best_score, self.score)
            self.y = PADDLE_Y-9
            self.vy = -min(8.5, 5.5+self.score*.17)
            self.vx = (self.x-self.paddle)/13
        if self.y > HEIGHT+10:
            self.lives -= 1
            if self.lives:
                self.serve()


def main():
    import tkinter as tk
    root = tk.Tk()
    root.title('Shuttle Rally | Badminton Mini Game')
    root.resizable(False, False)
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg='#174b43', highlightthickness=0)
    canvas.pack()
    game = Game()
    keys = set()
    paused = False

    def press(event):
        nonlocal game, paused
        key = event.keysym.lower()
        if key == 'space' and key not in keys:
            paused = not paused
        if key == 'r' and key not in keys:
            game = game.restart()
            paused = False
        keys.add(key)

    root.bind('<KeyPress>', press)
    root.bind('<KeyRelease>', lambda e: keys.discard(e.keysym.lower()))
    root.bind('<FocusOut>', lambda e: keys.clear())

    def tick():
        if not paused and game.lives:
            game.move(int(bool(keys & {'right','d'}))-int(bool(keys & {'left','a'})))
            game.step()
        canvas.delete('all')
        canvas.create_rectangle(20, 48, WIDTH-20, HEIGHT-28, outline='#a4c9b9', width=2)
        canvas.create_line(20, 220, WIDTH-20, 220, fill='#a4c9b9', dash=(5,5))
        canvas.create_text(18, 20, anchor='w', text=f'RALLY  {game.score}     BEST  {game.best_score}     LIVES  {game.lives}', fill='white', font=('Arial',15,'bold'))
        canvas.create_text(WIDTH-18, 20, anchor='e', text='Arrows / A D   |   Space   |   R', fill='white')
        p = game.paddle
        canvas.create_rectangle(p-50, PADDLE_Y, p+50, PADDLE_Y+12, fill='#f3c86c', outline='')
        x,y = game.x,game.y
        canvas.create_polygon(x,y-3,x-8,y-15,x+8,y-15,fill='white')
        canvas.create_oval(x-6,y-6,x+6,y+6,fill='#f3c86c',outline='')
        if paused or not game.lives:
            canvas.create_rectangle(130,155,510,280,fill='#10332e',outline='white')
            canvas.create_text(320,195,text='PAUSED' if paused else f'GAME OVER  |  Score: {game.score}',fill='white',font=('Arial',20,'bold'))
            canvas.create_text(320,240,text='Space to resume  /  R to restart' if paused else 'Press R to play again',fill='white')
        root.after(16,tick)
    tick()
    root.mainloop()

if __name__ == '__main__':
    main()
