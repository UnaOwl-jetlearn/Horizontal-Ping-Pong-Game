import pgzrun

WIDTH = 800
HEIGHT = 500

score = 0
speedx = 2
speedy = 2

ball = Actor("beach_ball.png")
ball.pos = (50,250)

bat = Rect((750,175),(40,150))


def update():
    global score
    global speedx,speedy

    ball.x += speedx
    ball.y += speedy

    if keyboard.up:
        bat.y += -5
    if keyboard.down:
        bat.y += 5
    
    if ball.bottom > HEIGHT:
        speedy = -speedy
    if ball.top < 0:
        speedy = -speedy

    if ball.colliderect(bat):
        speedx = -speedx

    if ball.left < 0:
        speedx = -speedx

    if ball.colliderect(bat):
        score = score + 1
    elif ball.right > WIDTH:
        score = score - 1
        ball.pos = (50,250)


def draw():
    screen.fill("yellow")
    ball.draw() 
    screen.draw.filled_rect((bat), color = "blue")
    screen.draw.text("Score: "+ str(score), (10,10), color = "black")


pgzrun.go()
