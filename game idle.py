import pygame
import random
pygame.init()
w=500
h=500
a=pygame.display.set_mode((w,h))
a.fill((100,255,100))
direction ='RIGHT'
x=232
y=234
width=15
height=15
vel=10
dir_x=0
dir_y=0
grow=0
snakelist=[[x,y]] 
len_of_thesnake=1


jump=True
jumpcount=10

food_x=50
food_y=100
food_width=15
food_height=15


run=True
while run:
    pygame.time.delay(100)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
         run=False
       
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] :
          dir_x=0
          dir_x-=vel 
          dir_y=0
    if keys[pygame.K_RIGHT]:
        dir_x=0
        dir_x+=vel
        dir_y=0
    if keys[pygame.K_UP]:
        dir_y=0
        dir_y-=vel
        dir_x=0
    if keys[pygame.K_DOWN]:
        dir_y=0
        dir_y+=vel
        dir_x=0
    if keys[pygame.K_SPACE]:
        jump=True
        y-=jumpcount**2
    if x < 0:
        x = w
    elif x > w:  
        x = 0
    if y < 0:
        y =h
    elif y > h:
        y = 0
    x=x+dir_x
    y=y+dir_y
    snakelist.append([x, y]) 
    if len(snakelist) > len_of_thesnake:
        del snakelist[0]
    for segment in snakelist[:-1]: 
        if segment == [x, y]:
             run =False
    
   

    
   
    

    a.fill((100,255,100))
    apple=pygame.draw.rect(a,(255,0,0),(food_x,food_y,food_width,food_height))
    for segment in snakelist:
        pygame.draw.rect(a, (0, 50, 0), (segment[0], segment[1], width,height))
    
    snake=pygame.draw.rect(a,(0,50,0),(x,y,width,height))
    
   
    if snake.colliderect(apple) :
          
          
          
          len_of_thesnake += 100
         
          

        
         
         
        
          food_x=random.randint(0,w-food_width)
          food_y=random.randint(0,h-food_height)
         
        
       
              

    pygame.display.update()  
        

        
     
        
    
    
pygame.quit()

