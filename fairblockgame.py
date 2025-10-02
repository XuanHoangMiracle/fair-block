import pygame
import os
pygame.init()
clock = pygame.time.Clock()

pygame.display.set_caption("Fairblock Game")
screen = pygame.display.set_mode((600, 200))
# load image
icon = pygame.image.load(os.path.join("assets", "nam.webp"))
bg = pygame.image.load(os.path.join("assets", "background.png"))
tree = pygame.image.load(os.path.join("assets", "tree.webp"))
nam = pygame.image.load(os.path.join("assets", "nam.webp"))
pygame.display.set_icon(icon)
pygame.display.set_caption("Fairblock Game")

nam = pygame.transform.scale(nam, (40, 40))
tree = pygame.transform.scale(tree, (40, 40))

bg_x = bg_y = 0
tree_x, tree_y = 600, 105
nam_x, nam_y = 0, 105

jum = False
y_default = 4
x_default = 10

score = 0

game_play = True


def check_collision():
    if nam_hcn.colliderect(tree_hcn):
        return False
    return True


def score_show():
    font = pygame.font.Font(None, 32)
    text = font.render("Score: " + str(int(score)), True, (255, 0, 255))
    screen.blit(text, (255, 30))

run = True
while run:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_play:
                jum = True
                score = score + 1
                if score % 5 == 0:
                    y_default += 1
                    x_default += 1
            if event.key == pygame.K_SPACE and game_play == False:
                game_play = True
            
    if game_play:
        bg_hcn = screen.blit(bg, (bg_x, bg_y))
        bg_hcn2 = screen.blit(bg, (bg_x + 600, bg_y))
        bg_x = bg_x - x_default
        if bg_x <= -600:
            bg_x = 0
        tree_hcn = screen.blit(tree, (tree_x, tree_y))
        tree_x = tree_x - x_default
        if tree_x <= -10:
            tree_x = 600

        nam_hcn = screen.blit(nam, (nam_x, nam_y))
        if jum and nam_y > 50:
            nam_y = nam_y - y_default
        else:
            jum = False
        if jum == False and nam_y < 105:
            nam_y = nam_y + y_default
        # hien thi diem
        score_show()
    else:
        bg_x = bg_y = 0
        tree_x, tree_y = 600, 105
        nam_x, nam_y = 0, 105
        score = 0
    game_play = check_collision()
    pygame.display.update()
