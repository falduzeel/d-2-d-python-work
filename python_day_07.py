import pygame,sys,random
pygame.init()
s=pygame.display.set_mode((400,300))
c=pygame.time.Clock();f=pygame.font.Font(None,48)
score=0
while 1:
 for e in pygame.event.get(): exit()if e.type==pygame.QUIT
 k=pygame.key.get_pressed()
 a,b=random.randint(1,20),random.randint(1,20);ans=a*b
 t=f.render(f"{a}×{b}=?",1,(255,255,255))
 if k[pygame.K_0:pygame.K_9+1].count(1):
  i=sum((k[pygame.K_0+i]-1)*10**i for i in range(10)if k[pygame.K_0+i])
  if i==ans:score+=1
 s.fill(0);s.blit(t,(120,100))
 s.blit(f.render(f"Score: {score}",1,(0,255,0)),(10,10))
 pygame.display.flip();c.tick(30)