from pygame import *
from random import randint

window = display.set_mode((700, 500))
display.set_caption('Hollow Knight 3')
background = transform.scale(image.load('grim.jpg'), (700, 500))
clock = time.Clock()
font.init()
fint = font.SysFont('Arial', 36)
font1 = font.SysFont('Arial', 70)
win_text = font1.render('Congratulations!', True, (0, 255, 0))
loose_text = font1.render('Bad Luck!', True, (255, 0, 0))

lost = 0
scoro = 0

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, player_hight, player_width):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (player_width, player_hight))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 700 - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('ATACK.png', self.rect.centerx, self.rect.top, 10, 50, 35)
        bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.y = 0
            self.rect.x = randint(50, 600)
            lost = lost + 1
class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
    
bullets = sprite.Group()
knight = Player('knight_crop.png', 350, 400, 10, 100, 70)
monsters = sprite.Group()
for i in range(5):
    monster = Enemy('moth.png',  randint(50, 600), 0, randint(1, 3), 70, 90)
    monsters.add(monster)

gameme = True
finish = False
while gameme:
    for e in event.get():
        if e.type == QUIT:
            gameme = False
        if e.type == MOUSEBUTTONDOWN:
            if e.button == 1:
                knight.fire()
    if not finish:
        window.blit(background, (0, 0))
        knight.update()
        knight.reset()
        monsters.update()
        monsters.draw(window)
        bullets.update()
        bullets.draw(window)
        text_lost = fint.render('мигрантов: ' + str(lost), True, (255, 255, 255))
        window.blit(text_lost, (10, 10))
        text_scoro = fint.render('депортировано: ' + str(scoro), True, (255, 255, 255))
        window.blit(text_scoro, (10, 40))
        if sprite.spritecollide(knight, monsters, False) or lost >= 3:
            finish = True
            window.blit(loose_text, (250, 200))
        collides = sprite.groupcollide(monsters, bullets, True, True)
        for i in collides:
            scoro += 1
            monster = Enemy('moth.png',  randint(50, 600), 0, randint(1, 3), 70, 90)
            monsters.add(monster)
        if scoro >= 10:
            finish = True
            window.blit(win_text, (200, 200))
    display.update()  
    clock.tick(60)

