import pygame
import random
import math
import sys


width,height=600,800
FPS=60
SPAWN_EVERY_MS=900

MIN_SPAWN_MS=350
SPAWN_ACCEL=0.995

BALOON_MIN_R,BALOON_MAX_R=22,42
BALOON_MIN_SPEED,BALOON_MAX_SPEED=1.2,2.6

BALOON_COLOURS=[
    (244,67,54),
    (233,30,99),
    (156,39,176),
    (103,58,183),
    (63,81,181),
    (33,150,243),
    (0,188,212),
    (0,150,136),
    (76,175,80),
    (139,195,74),
    (255,235,59),
    (255,139,7),
    (255,152,0),
    
]


class balloon:
    def __init__(self):
        self.r=random.randint(BALOON_MIN_R,BALOON_MAX_R)
        self.x=random.randint(self.r+10,width -self.r-10)
        self.y=height + self.r +random.randint(10,60)
        self.speed=random.uniform(BALOON_MIN_SPEED,BALOON_MAX_SPEED)
        self.color=random.choice (BALOON_COLOURS)

        self.sway_phase=random.uniform(0,math.tau)
        self.sway_speed=random.uniform(0.005,0.015)
        self.sway_ampl=random.uniform(8,18)

    def update(self):
        self.y-=self.speed

        self.sway_phase+=self.sway_speed
        self.x+=math.cos(self.sway_phase)*0.6

    def is_offscreen(self):
        return self.y+self.r<-40
    
    def contains_point(self,px,py):

        return (px - self.x)**2 + (py - self.y)**2 <= self.r**2
    
    def draw(self,surf):

        string_len=int(self.r*1.8)
        end_y=int(self.y + self.r +string_len)
        pygame.draw.line(surf, (60, 60, 60), (int(self.x), int(self.y + self.r - 5)), (int(self.x), end_y), 2)

        pygame.draw.circle(surf,self.color,(int(self.x),int(self.y)),self.r)
        highlight_pos=(int(self.x-self.r*0.35),int(self.y-self.r*0.35))
        
        pygame.draw.circle(surf,(255,255,255),highlight_pos,max(3,int(self.r*0.18)))

        points = [
            


            (int(self.x - 4), int(self.y + self.r - 6)),

            (int(self.x + 4), int(self.y + self.r - 6)),

            (int(self.x), int(self.y + self.r + 2)),

        ]
        pygame.draw.polygon(surf,self.color,points)
    

class particles:

    def __init__(self,x,y,color):
        self.x=x
        self.y=y
        self.vx=random.uniform(-0.4,0.4)
        self.vy=random.uniform(-0.4,0.4)
        self.life=random.randint(18,28)
        self.r=random.randint(2,4)

        self.color=tuple(min(255,int(c*1.15)) for c in color)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vx *= 0.95
        self.vy *= 0.95
        self.life -= 1

    def draw(self,surf):

        fade_r=max(0, int(self.r * (self.life/28)))
        if fade_r>0:
            pygame.draw.circle(surf,self.color,(int(self.x),int(self.y)),fade_r)


    @property
    def dead(self):
        return self.life<=0
    

def main():

    pygame.init()

    pygame.display.set_caption("Pop the Balloon 🎈 — Click to pop!")

    screen = pygame.display.set_mode((width, height))

    clock = pygame.time.Clock()

    font = pygame.font.SysFont("arial", 28, bold=True)

    small_font = pygame.font.SysFont("arial", 18)

    balloons = []

    particles = []

    score = 0

# spawn timer

    SPAWN_EVENT = pygame.USEREVENT + 1

    spawn_interval = SPAWN_EVERY_MS

    pygame.time.set_timer(SPAWN_EVENT, int(spawn_interval))

    running = True

    while running:
        dt=clock.tick(FPS)

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

            elif event.type == SPAWN_EVENT:
                balloons.append(balloon())

                spawn_interval=max(MIN_SPAWN_MS, int(spawn_interval*SPAWN_ACCEL))

                pygame.time.set_timer(SPAWN_EVENT,spawn_interval)

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button==1:
                mx,my =event.pos

                popped_any = False
                for i in range (len(balloon) -1,-1,-1):
                    b=balloon[i]
                    if b.contains_point(mx,my):
                        score += 10
                        popped_any=True
                        for _ in range(18):
                            particles.append(particles(b.x, b.y, b.color))
                        balloons.pop(i)
                        break
                # optional: slight penalty for misclick
                # if not popped_any: score = max(0, score - 1)

        # update
        for b in balloons:
            b.update()
        balloons = [b for b in balloons if not b.is_offscreen()]

        for p in particles:
            p.update()
        particles = [p for p in particles if not p.dead]

        # draw
        screen.fill((245, 250, 255))

        # subtle sky gradient
        for y in range(0, height, 4):
            shade = 250 - int(80 * (y / height))
            pygame.draw.rect(screen, (shade, shade, 255), (0, y, width, 4))

        for b in balloons:
            b.draw(screen)
        for p in particles:
            p.draw(screen)

        # UI: score
        score_surf = font.render(f"Score: {score}", True, (30, 30, 30))
        screen.blit(score_surf, (16, 14))

        hint = small_font.render("Left-click balloons to pop • ESC to quit", True, (60, 60, 60))
        screen.blit(hint, (16, 50))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()





            

        

    
        

