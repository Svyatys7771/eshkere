from superwires import games
import random
games.init(1024,800,60)
wall_image = games.load_image("wall.jpg", transparent=False)
games.screen.background = wall_image

class Rocket(games.Sprite):
    image = games.load_image('rocket.jpg')
    def __init__(self, x, y, up, down, ii):
        super().__init__(image = Rocket.image, y = y, x = x)
        self.up = up
        self.down = down
        self.ii = ii
    def update(self):
        if self.bottom < games.screen.height:
            if games.keyboard.is_pressed(self.down) and self.ii == False:
                self.y += 5
            elif ball.dy > 0 and self.ii == True:
                self.y += 2
        if self.top > 0:         
            if games.keyboard.is_pressed(self.up) and self.ii == False:
                self.y -= 5
            elif ball.dy < 0 and self.ii == True:
                self.y -= 2
        if self.overlaps(ball):
            ball.dx = -ball.dx
            music_recapture.play()
        if score.value > 10 or score_2.value > 10:
                score.destroy()
                score_2.destroy()
                ball.destroy()
                grid.destroy()
                if score.value > 29:
                    text_win = Text(x = 512, y = 400, text = 'Выйграла левая ракетка!', size = 60, color = 'white', menu = False)
                else:
                    text_win = Text(x = 512, y = 400, text = 'Выйграла правая ракетка!', size = 60, color = 'white', menu = False)
                games.screen.add(text_win)
                self.destroy()
                
class Ball(games.Sprite):
    image = games.load_image('ball.jpg')
    def __init__(self, x, y, dx, dy):
        super().__init__(image = Ball.image, y = y, x = x, dx = dx, dy = dy)
    def update(self):
        if self.right > games.screen.width:
            self.x = the_rocket.x + 40
            self.y = the_rocket.y
            random_value = random.randint(0,1)
            if random_value == 1:
                ball.dy = -ball.dy
            score.value += 1
        if self.left < 0:
            self.x = the_rocket_2.x - 40
            self.y = the_rocket_2.y
            self.x = the_rocket_ii.x - 40
            self.y = the_rocket_ii.y
            random_value = random.randint(0,1)
            if random_value == 1:
                ball.dy = -ball.dy
            score_2.value += 1
        if self.bottom > games.screen.height or self.top < 0:
            self.dy = -self.dy
    def handle_caught(self):
        self.dy = -self.dy
        self.dx = -self.dx

class Text_Choice(games.Text):
    def __init__(self, x, y, text, size, color):
        super().__init__(value = text, size = size, color = color, x = x, y = y, is_collideable = True)
    def update(self):
        if games.keyboard.is_pressed(games.K_1) or games.keyboard.is_pressed(games.K_2):
            if games.keyboard.is_pressed(games.K_1):
                games.screen.add(the_rocket_ii)
            else:
                games.screen.add(the_rocket_2)
            games.screen.add(the_rocket)
            games.screen.add(grid)
            games.screen.add(ball)
            games.screen.add(score)
            games.screen.add(score_2)
            self.destroy()
            
class Text(games.Text):
    def __init__(self, x, y, text, size, color, menu):
        super().__init__(value = text, size = size, color = color, x = x, y = y, is_collideable = True)
        self.menu = menu
    def update(self):
        if self.menu == True:
            if games.keyboard.is_pressed(games.K_1) or games.keyboard.is_pressed(games.K_2):
                self.destroy()
        
class Image(games.Sprite):
    def __init__(self, image, y, x, menu):
        super().__init__(image = image, y = y, x = x)
        self.menu = menu
    def update(self):
        if self.menu == True:
            if games.keyboard.is_pressed(games.K_1) or games.keyboard.is_pressed(games.K_2):
                    self.destroy()
        
logo = Image(image = games.load_image('logo.jpg'), y = 350, x = 512, menu = True)
grid = Image(image = games.load_image('grid.jpg'), y = 400, x = 512, menu = False)
music_recapture = games.load_sound('sound_recapture.mp3')
text_menu_logo = Text(x = 512, y = 475, text = 'Ping - Pong', size = 60, color = 'white', menu = True)
text_menu_greeting = Text(x = 512, y = 525, text = 'Для выбора игры нажмите:', size = 30, color = 'white', menu = True)
text_menu_choice = Text_Choice(x = 512, y = 550, text = '1 - Игра с компьютером        2 - Игра вдвоем', size = 30, color = 'white')
the_rocket = Rocket(x = 14, y = 300, up = games.K_w, down = games.K_s, ii = False)
the_rocket_2 = Rocket(x = 1010, y = 250, up = games.K_UP, down = games.K_DOWN, ii = False)
the_rocket_ii = Rocket(x = 1010, y = 250, up = False, down = False, ii = True)
ball = Ball(x = 512, y = 400, dx = 3, dy = 3)
score = Text(x = 450, y = 100, text = 0, size = 50, color = 'white', menu = False)
score_2 = Text(x = 574, y = 100, text = 0, size = 50, color = 'white', menu = False)
games.screen.add(logo)
games.screen.add(text_menu_logo)
games.screen.add(text_menu_greeting)
games.screen.add(text_menu_choice)
games.screen.mainloop()


