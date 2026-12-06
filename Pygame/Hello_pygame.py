#在init函数的帮助下导入和初始化pygame模块
import pygame, sys
pygame.init ()

#设置首选pygame显示窗口的大小，并为其提供标题
screen = pygame.display.set_mode ((640,480))
pygame.display.set_caption ("Hello,I'm pygame!")

while True:
    for event in pygame.event.get ():
        if event.type == pygame.QUIT:
            pygame.quit ()
            sys.exit ()