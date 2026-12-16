import pygame
from math import sqrt
import asyncio

async def main():

    pygame.init()

    screen=pygame.display.set_mode((700, 800))
    pygame.display.set_caption(("PROJECT MOTU"))

    running=True


    walk_frames = []
    blindwalk_frames = []

    for i in range(1, 4):
        image = pygame.image.load(f"kass_konnib{i}.png").convert_alpha()
        
        bounds = image.get_bounding_rect()
        image = image.subsurface(bounds).copy()
        
        image = pygame.transform.smoothscale(image, (70, 70))
        walk_frames.append(image)
        
    for i in range(1,4):
        image=pygame.image.load(f"pimekass{i}.png").convert_alpha()
        
        bounds = image.get_bounding_rect()
        image = image.subsurface(bounds).copy()
        
        image = pygame.transform.smoothscale(image, (70, 70))
        blindwalk_frames.append(image)
        
    professor1=pygame.image.load("hazardkalev1.png").convert_alpha() #...
    bounds = professor1.get_bounding_rect()
    professor1 = professor1.subsurface(bounds).copy()
    professor1=pygame.transform.smoothscale(professor1, (80, 70))

    professor2 = pygame.image.load("hazardburk1.png").convert_alpha() #...............
    bounds = professor2.get_bounding_rect()
    professor2 = professor2.subsurface(bounds).copy()
    professor2 = pygame.transform.smoothscale(professor2, (80, 70))

    eyes=pygame.image.load("silmamunad.png").convert_alpha()
    bounds=eyes.get_bounding_rect()
    eyes=eyes.subsurface(bounds).copy()
    eyes=pygame.transform.smoothscale(eyes, (60,50))

    red_bull=pygame.image.load("redbull.png").convert_alpha()
    bounds=red_bull.get_bounding_rect()
    red_bull=red_bull.subsurface(bounds).copy()
    red_bull=pygame.transform.smoothscale(red_bull, (20, 50))

    mikrolaine=pygame.image.load("mikrolaine.png").convert_alpha()
    bounds=mikrolaine.get_bounding_rect()
    mikrolaine=mikrolaine.subsurface(bounds).copy()
    mikrolaine=pygame.transform.smoothscale(mikrolaine, (90, 80))

    audikas=pygame.image.load("tool.png").convert_alpha()
    bounds=audikas.get_bounding_rect()
    audikas=audikas.subsurface(bounds).copy()
    audikas=pygame.transform.smoothscale(audikas, (80, 80))

    paberid=pygame.image.load("paberid.png").convert_alpha()
    bounds=paberid.get_bounding_rect()
    paberid=paberid.subsurface(bounds).copy()
    paberid=pygame.transform.smoothscale(paberid, (60, 60))

    paradiis=pygame.image.load("uks_paradiisi.png").convert_alpha()
    bounds=paradiis.get_bounding_rect()
    paradiis=paradiis.subsurface(bounds).copy()
    paradiis=pygame.transform.smoothscale(paradiis, (80, 80))

    keemia=pygame.image.load("keemia.png").convert_alpha()
    bounds=keemia.get_bounding_rect()
    keemia=keemia.subsurface(bounds).copy()
    keemia=pygame.transform.smoothscale(keemia, (60, 60))

    suitsupaus=pygame.image.load("suituspaus.png").convert_alpha()
    bounds=suitsupaus.get_bounding_rect()
    suitsupaus=suitsupaus.subsurface(bounds).copy()
    suitsupaus=pygame.transform.smoothscale(suitsupaus, (140, 140))

    hiir=pygame.image.load("hiir.png").convert_alpha()
    bounds=hiir.get_bounding_rect()
    hiir=hiir.subsurface(bounds).copy()
    hiir=pygame.transform.smoothscale(hiir, (60, 60))

    physicum=pygame.image.load("physicum.png").convert_alpha()
    bounds=physicum.get_bounding_rect()
    physicum=physicum.subsurface(bounds).copy()
    physicum=pygame.transform.smoothscale(physicum, (80, 80))

    moodle=pygame.image.load("moodle.png").convert_alpha()
    bounds=moodle.get_bounding_rect()
    moodle=moodle.subsurface(bounds).copy()
    moodle=pygame.transform.smoothscale(moodle, (60, 60))

    voodi=pygame.image.load("voodi.png").convert_alpha()
    bounds=voodi.get_bounding_rect()
    voodi=voodi.subsurface(bounds).copy()
    voodi=pygame.transform.smoothscale(voodi, (110, 90))

    kittel=pygame.image.load("kittel.png").convert_alpha()
    bounds=kittel.get_bounding_rect()
    kittel=kittel.subsurface(bounds).copy()
    kittel=pygame.transform.smoothscale(kittel, (80, 100))

    eheviin=pygame.image.load("eheviin.png").convert_alpha()
    bounds=eheviin.get_bounding_rect()
    eheviin=eheviin.subsurface(bounds).copy()
    eheviin=pygame.transform.smoothscale(eheviin, (50, 80))

    #YLDSEADED
    x=100 #horisontaalne asukoht
    y=650
    speed=5 #mitu pikselit ta framei kohta liigub
    speed_y=0
    professor_speed=2
    gravity=0.6
    time=pygame.time.Clock() #mängu kiirus
    ground=True
    energy_boost=False
    iris=None
    anti_iris=None
    closing_center=None
    throwables = [1000] #list mis hoiab visatavate esemete andmeid; number aja peale algust, millal esimese ese visatakse
    green_level = 0
    walk_frame = 0
    walk_timer = 0
    facing_left = True

    def green():
        nonlocal game_state
        if game_state == "exploding":
            step = 255/5
            nonlocal green_level
            green_level += step

        if green_level >= 255:
            green_level = 0
        overlay = pygame.Surface(screen.get_size())
        overlay.set_alpha(green_level)
        overlay.fill((0, 255, 0))
        screen.blit(overlay, (0, 0))

    def throwable(speed_throwable):
            dx = character.x - hazard.x
            dy = character.y - hazard.y
            distance = sqrt(dx**2 + dy**2)
            dx /= distance
            dy /= distance
            vx = dx * speed_throwable
            vy = dy * speed_throwable
            throwable = {"x": hazard.x, "y": hazard.y, "vx": vx, "vy": vy}
            return throwable
        

    def load_level(level):
        throwable = None
        hazard=None
        redbull=None
        projectile = False
        throwable_frequency = 0
        speed_throwable = 0
        
        if level==-1: #wakey-wakey!
            platforms=[pygame.Rect(300,200,100,16)]
            goal=pygame.Rect(600,630,40,40)
            professor_left=0
            professor_right=0
            redbull=pygame.Rect(300, 660, 20, 40)
            
        elif level==0: #esimene platvorm
            platforms=[
                pygame.Rect(300,610,100,16)
                ]
            goal=pygame.Rect(600,620,40,40)
            professor_left=0
            professor_right=0
            
        elif level==1: #COMMUTE
            platforms=[
                pygame.Rect(170,610,100,16), #x, y, laius, kõrgus
                pygame.Rect(350,535,100,16),
                pygame.Rect(540,460,100,16)
                ]
            
            goal=pygame.Rect(580,390,40,40)
            professor_left=500
            professor_right=700
            
        elif level==2: #UNI
            platforms=[
                pygame.Rect(590,610,100,16), #x, y, laius, kõrgus
                pygame.Rect(350,535,100,16),
                pygame.Rect(540,460,100,16),
                pygame.Rect(270,380,100,16),
                pygame.Rect(450,290,100,16)
                ]
            
            goal=pygame.Rect(460,220,40,40)
            hazard=pygame.Rect(300,665,40,40)
            professor_left=300
            professor_right=450
            
        elif level==3: #loeng #1
            platforms=[
                pygame.Rect(200,250,100,16),
                pygame.Rect(350,470,100,16)
                ]
            
            goal=pygame.Rect(100,80,40,40)
            hazard=pygame.Rect(300,665,40,40)
            professor_left=300
            professor_right=630
            redbull=pygame.Rect(570, 660, 20, 40)
            
        elif level==4: #LUNCH
            platforms=[ #x, y, laius, kõrgus
                pygame.Rect(100,180,100,16),
                pygame.Rect(250,270,100,16),
                pygame.Rect(350,380,200,16), #x, y, laius, kõrgus
                pygame.Rect(450,490,100,16),
                pygame.Rect(550,600,100,16)
                ]
            
            goal=pygame.Rect(120,125,40,40)
            hazard=pygame.Rect(400,345,40,40)
            professor_left=340
            professor_right=540
        
        elif level==5: #loeng 2
            platforms=[ #x, y, laius, kõrgus
                pygame.Rect(90,370,100,16),
                pygame.Rect(120,480,100,16),
                pygame.Rect(150,590,100,16),
                pygame.Rect(450,170,100,16),
                pygame.Rect(490,360,50,16)
                ]
            
            goal=pygame.Rect(460,115,40,40)
            hazard=pygame.Rect(300,665,40,40)
            professor_left=300
            professor_right=550
            redbull=pygame.Rect(110, 330, 20, 40)
            
        elif level==6: #protokollid
            platforms=[ #x, y, laius, kõrgus
                pygame.Rect(50,600,120,16),
                pygame.Rect(200,490,80,16),
                pygame.Rect(350,380,120,16),
                pygame.Rect(500,270,80,16),
                pygame.Rect(350,160,120,16),
                pygame.Rect(150,180,80,16)
                ]
            
            goal=pygame.Rect(160,130,40,40)
            hazard=pygame.Rect(50,565,40,40)
            professor_left=50
            professor_right=170
            
        elif level==7: #pogene keemikumist
            platforms=[ #x, y, laius, kõrgus
                pygame.Rect(300,440,100,16),
                pygame.Rect(600,600,100,16),
                pygame.Rect(500,500,100,16),
                pygame.Rect(550,400,100,16),
                pygame.Rect(400,320,100,16),
                pygame.Rect(100,500,100,16),
                pygame.Rect(0,390,100,16),
                pygame.Rect(140,180,80,16)
                ]
            
            goal=pygame.Rect(140,100,40,40)
            hazard=pygame.Rect(330,405,40,40)
            professor_left=0
            professor_right=0
            redbull=pygame.Rect(40, 350, 20, 40)
            projectile=True
            throwable_frequency = 1000
            speed_throwable = 5
            
        elif level==8: 
            platforms=[ #x, y, laius, kõrgus
                pygame.Rect(300,440,100,16),]
            
            goal=pygame.Rect(160,140,40,40)
            hazard=pygame.Rect(330,405,40,40)
            professor_left=0
            professor_right=0
            projectile=True
            throwable_frequency = 500
            speed_throwable = 10
            
            
        elif level==9: #kodutööd
            platforms=[ #x, y, laius, kõrgus
                pygame.Rect(50,600,120,16),
                pygame.Rect(200,490,80,16),
                pygame.Rect(350,380,120,16),
                pygame.Rect(570,175,80,15),
                pygame.Rect(360,175,120,16),
                pygame.Rect(115,275,80,16)
                ]
            
            goal=pygame.Rect(590,125,40,40)
            professor_left=0
            professor_right=0
            projectile=False
            
        elif level==10: #tudu!
            platforms=[
                pygame.Rect(300,610,100,16)
                ]
            goal=pygame.Rect(580,630,40,40)
            professor_left=0
            professor_right=0

        if level==11: #TEISIPAEV
            platforms=[pygame.Rect(300,200,100,16)]
            goal=pygame.Rect(600,630,40,40)
            professor_left=0
            professor_right=0
            redbull=pygame.Rect(300, 660, 20, 40)
                    
        return platforms, goal, hazard, professor_left, professor_right, redbull, projectile, throwable_frequency, speed_throwable

    professors = {
        2: professor2,
        3: professor1,
        4: professor1,
        5: professor2,
        6: professor2,
        7: professor1,
        8: professor1
    }

    vanasonad = {
        -1:"ei lõppe tegija töö\nja magaja uni",
        0:"kaks kassi\nei sünni ühte kotti",
        1:"raske õppustel,\nkerge lahingus",
        2:"arg koer, terve nahk",
        3:"kes ei tööta,\nsee ei söö",
        4:"annaks sõbralle kooki,\naga enesel ei ole leibagi",
        5:"ei ükski sünni targaks",
        6:"austa tööd,\ntöö austab sind",
        7:"kuidas küli, nõnda vili",
        8:"ega kõik lapsed saa\nEmajõe kaldale",
        9:"homseks hoia leiba,\naga mitte tööd!",
    }

    redbull_eyes = {
        -1: eyes,
        3: red_bull,
        5: red_bull,
        7: red_bull,
        11: eyes
    }

    goals={
        -1:eheviin,
        0:kittel,
        1:physicum,
        2:audikas,
        3:suitsupaus,
        4:mikrolaine,
        5:keemia,
        6:moodle,
        7:paradiis,
        8:hiir,
        9:paberid,
        10:voodi,
        11:kittel
    }

    level=-1#seadistab leveli
    platforms, goal, hazard, professor_left, professor_right, redbull, projectile, throwable_frequency, speed_throwable = load_level(level)

    game_state="menu" #mängu staatus

    font=pygame.font.Font("ARIALBD.TTF", 60)
    smallfont=pygame.font.Font("ARIALBD.TTF", 24)

    while running: #mäng algab
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running=False
                
            if event.type==pygame.KEYDOWN: #hypped, restart, uus level
                if event.key==pygame.K_UP and ground and game_state=="playing": #HYPE
                    if energy_boost:
                        speed_y=-17
                    else:
                        speed_y=-12
                    ground=False
                    
                if event.key == pygame.K_r and game_state!="menu" and game_state!="credits": #RESTART
                    x = 100
                    y = 650
                    speed_y = 0
                    ground = True
                    platforms, goal, hazard, professor_left, professor_right, redbull, projectile, throwable_frequency, speed_throwable = load_level(level)
                    professor_speed = 2
                    game_state = "playing"
                    energy_boost=False
                    
                if event.key == pygame.K_SPACE and game_state=="won": #LEVELITE VAHETAMINE
                    if level < 10:
                        level+=1
                        platforms, goal, hazard, professor_left, professor_right, redbull, projectile, throwable_frequency, speed_throwable = load_level(level)
                        x = 100
                        y = 650
                        speed_y = 0
                        professor_speed = 2
                        ground = True
                        game_state = "playing"
                        energy_boost=False
                        iris=0
                        
                if event.key == pygame.K_SPACE and game_state=="menu":
                    game_state="playing"
                    iris=0
            
        if game_state=="menu":
            screen.fill((20,10,35))
            
            title=font.render("PROJECT MOTU", True, (255, 40, 170))
            title_rect = title.get_rect(center=(350,300))
            screen.blit(title, title_rect)
        
            if pygame.time.get_ticks() % 1000 < 500:
                start_text = smallfont.render(
                    "PRESS SPACE TO PLAY", True, (0, 255, 230)
                )
                start_rect=start_text.get_rect(center=(350,500))
                screen.blit(start_text, start_rect)
            
            pygame.display.flip()
            time.tick(60)
            await asyncio.sleep(0)
            continue
         
      
        moving = False

        if game_state == "playing":
            keyboard = pygame.key.get_pressed()

            if keyboard[pygame.K_LEFT]:
                x -= speed
                moving = True
                facing_left = False

            if keyboard[pygame.K_RIGHT]:
                x += speed
                moving = True
                facing_left = True

        if moving and ground:
            walk_timer += 1

            if walk_timer >= 8:
                walk_timer = 0
                walk_frame = (walk_frame + 1) % 3
        else:
            walk_frame = 0
            walk_timer = 0

        if x < 0:
            x = 0
        if x + 40 > screen.get_width():
            x = screen.get_width() - 40

            
        time.tick(60) #fps
        
        last_ground=y+50 #mäletab kus tegelane enne hypet oli
        
        if game_state!="closing":
            speed_y+=gravity #gravitatsioon
            y+=speed_y
            ground=False
        if y<0:
            y=0
            speed_y=0
        
        if y>=650: #tekitab "põranda"
            y=650
            speed_y=0
            ground=True
            
        character=pygame.Rect(int(x), round(y), 40, 50) #tegelane
        
        for platform in platforms: #platvormid!
            if (speed_y>=0
                and last_ground <=platform.top
                and y + 50 >= platform.top
                and character.right>platform.left
                and character.left<platform.right):
                
                y= platform.top - 50 #collision
                speed_y=0
                ground=True
                break
        
        if game_state=="exploding":
            explosion_timer+=1
            if explosion_timer>=17:
                game_state="lost"
            
        if game_state=="playing": #PLAYING
            if hazard is not None:
                hazard.x+=professor_speed
                if hazard.left <= professor_left or hazard.right >= professor_right:
                    professor_speed=-professor_speed
            if redbull is not None: #ENERGIAJOOK
                if character.colliderect(redbull):
                    energy_boost = True
                    redbull = None
            if character.colliderect(goal): #W
                game_state="landing"
                goal=None
                walk_frame = 0
                walk_timer = 0
            elif hazard is not None and character.colliderect(hazard): #L
                game_state="exploding"
                explosion_timer=0
                explosion_center=character.center
                
        if game_state=="landing" and ground:
            if level==10:
                game_state= "final"
                final_start = pygame.time.get_ticks()
            else:
                character=pygame.Rect(int(x), round(y), 40, 50)
                closing_center=character.center
                anti_iris=1100
                game_state="closing"
        
        #joonistused
        screen.fill((20, 10, 35)) #joonistab iga kord ekraani pmst uuesti
        pygame.draw.rect(screen, (0, 255, 230), (0, 700, 800, 100))
        if redbull is not None:
            img=redbull_eyes.get(level)
            if img is not None:
                screen.blit(img, redbull)
                
        for platform in platforms: #platvorm
            pygame.draw.rect(screen, (0, 255, 230), platform)
            
        if goal is not None:
            
            if level == 8:
                if goal.y < 300:
                    goal.y += 1
                elif goal.x < 300:
                    goal.x += 5
                elif goal.y < 400:
                    goal.y += 1
                elif goal.x < 500:
                    goal.x += 5
                elif goal.y < 660:
                    goal.y += 1

            img = goals.get(level)

            if img is not None:
                if level == 3:
                    screen.blit(img, (goal.x - 145, goal.y + 30))
                else:
                    screen.blit(img, goal)
            else:
                pygame.draw.rect(screen, (0, 255, 0), goal)
                
        if hazard is not None:
            professor_image = professors.get(level, professor1)

            professor_rect = professor_image.get_rect(
                midbottom=hazard.midbottom
            )

            screen.blit(professor_image, professor_rect)

        if projectile and game_state=="playing": #visatavad esemed
            last_throw = throwables[0]
            time_now = pygame.time.get_ticks()
            if (time_now - last_throw) > throwable_frequency:
                throwables[0] = time_now
                ese = throwable(speed_throwable)
                throwables.append(ese)
                
            for single_throwable in throwables[1:]: #käib läbi visatavate esemete listi ja loob iga eseme eraldi ekraanile
                pygame.draw.circle(screen,(255, 0, 0),(int(single_throwable["x"]), int(single_throwable["y"])), 5)
                single_throwable["x"] += single_throwable["vx"]
                single_throwable["y"] += single_throwable["vy"]
                throwable_rect = pygame.Rect(single_throwable["x"] - 5,single_throwable["y"] - 5, 10, 10)

                if len(throwables) > 1 and character.colliderect(throwable_rect):
                    game_state="exploding"
                    explosion_timer=0
                    explosion_center=character.center
                    throwables = [1000]
                    projectile = None
                    break
                
            if level == 8: #rohepesu tarvis
                green()

        
        if game_state=="playing":
            if level==-1:
                if redbull is not None:
                    pygame.draw.circle(screen, (0, 0, 0), [x+20, y+25], 1000, 900)
                    instruction= "MONDAY MORNING\nFIND YOUR EYES"
                else:
                    instruction= "MONDAY MORNING\nFIND THE WILL TO LIVE"
            elif level==0:
                instruction= "HOME\nGET DRESSED!"
            elif level==1:
                instruction= "COMMUTE\nGET TO UNI!"
            elif level==2:
                instruction= "PHYSICUM\nAVOID YOUR PROFESSOR!"
            elif level==3:
                if redbull is not None:
                    instruction= "LECTURE\nDRINK RED BULL TO FEEL HOPE AGAIN"
                else:
                    instruction= "LECTURE\nGET OUT OF THE LECTURE!"
            elif level==4:
                instruction= "LUNCH BREAK\nMICROWAVE YOUR MEAL!"
            elif level==5:
                if redbull is not None:
                    instruction= "LAB\nCONSUME RED BULL, DON'T DRINK METHANOL"
                else:
                    instruction= "LAB\nFINISH THE EXPERIMENT!"
            elif level==6:
                instruction= "CHEMICUM\nSUBMIT OVERDUE PAPERS"
            elif level==7:
                instruction= "CHEMICUM\nGET OUT OF THE CHEMICUM"
            elif level==8:
                instruction= "LIBRARY\nFIGHT AGAINST GREENWASHING"
            elif level==9:
                instruction= "HOME\nSTUDY FOR UNGODLY AMOUNT OF HOURS"
            elif level==10:
                instruction= "HOME\nGO TO SLEEP"
            elif level==11:
                instruction= "TUESDAY MORNING\nFIND YOUR EYES AGAIN"
                if redbull is not None:
                    pygame.draw.circle(screen, (0, 0, 0), [x+20, y+25], 1000, 900)

            if pygame.time.get_ticks() % 1000 > 500:
                for i, line in enumerate(instruction.splitlines()):
                    instruction_text=smallfont.render(line, True, (255,255,255))
                    instruction_rect=instruction_text.get_rect(
                        center=(350, 40 + i*40)
                    )
                    screen.blit(instruction_text, instruction_rect)
        
        if game_state=="exploding":
            radius=explosion_timer*20
            pygame.draw.circle(screen,(255,80,0),explosion_center, radius)
            pygame.draw.circle(screen,(255,230,0),explosion_center, max(1, radius//2)) #// on täisarvuline jagamine
       
        elif game_state!="lost":
           
            if level in (-1, 11) and redbull is not None:
                cat_image = blindwalk_frames[walk_frame]
            else:
                cat_image = walk_frames[walk_frame]

            if facing_left:
                cat_image = pygame.transform.flip(cat_image, True, False)

            cat_rect = cat_image.get_rect(
                center=(int(x) + 20, int(y) + 15)
            )

            screen.blit(cat_image, cat_rect)
        
        message=None
        if game_state=="won":
            screen.fill((38,33,255))
            message=vanasonad.get(level)
        elif game_state=="lost":
            screen.fill((38,33,255))
            if level == 8 and green_level > 205:
                message="ROHEPESU VÕITIS :("
            else:
                message="GAME OVER"
        if message:
                
            text=font.render(message, True, (255,255,255))
            text_rect=text.get_rect(center=screen.get_rect().center) #GET RECT (rekt?)
            screen.blit(text,text_rect)
        if game_state=="lost":
            if pygame.time.get_ticks() % 1000 > 500:
                restart_text=smallfont.render(
                    "PRESS R TO RESTART", True, (0, 255, 255)
                )
                restart_rect=restart_text.get_rect(
                    center=(screen.get_width()//2, 60)
                )
                screen.blit(restart_text, restart_rect)
        if game_state=="won":
            throwables = [1000]
            projectile = None
            if pygame.time.get_ticks() % 1000 > 500:
                restart_text=smallfont.render(
                    "PRESS SPACE TO CONTINUE", True, (0, 255, 255)
                )
                restart_rect=restart_text.get_rect(
                    center=(screen.get_width()//2, 60)
                )
                screen.blit(restart_text, restart_rect)
            
        if iris is not None: #IRIS TRANSITION 1
            overlay=pygame.Surface((700,800), pygame.SRCALPHA)
            overlay.fill((0,0,0,255))       
            pygame.draw.circle(
                overlay,
                (0,0,0,0),
                (350,400),
                iris
            )       
            screen.blit(overlay, (0,0))
            iris+=15    
            if iris>550:
                iris=None
                
        if game_state=="closing":
            overlay=pygame.Surface((700,800), pygame.SRCALPHA)
            overlay.fill((0,0,0,225))
            pygame.draw.circle(
                overlay,
                (0,0,0,0),
                closing_center,
                anti_iris
            )
            screen.blit(overlay,(0,0))
            anti_iris-=25
            
            if anti_iris<=0:
                if level==11:
                    game_state="credits"
                    credits_start = pygame.time.get_ticks()
                else:
                    game_state="won"
                    
        if game_state=="final":
            elapsed=pygame.time.get_ticks() - final_start
            if elapsed < 1500:
                alpha= int(elapsed/1500*255)
                overlay=pygame.Surface((700,800), pygame.SRCALPHA)
                overlay.fill((0,0,0, alpha))
                screen.blit(overlay, (0,0))
                
            elif elapsed < 3000:
                screen.fill((0,0,0))
                
            elif elapsed < 3800:
                screen.fill((0,0,0))
                radius=int((elapsed-3000)/800*600)
                
                pygame.draw.circle(
                    screen, (255,80,0),(350,400), radius
                )
                pygame.draw.circle(
                    screen, (255,230,0), (350,400), radius//2
                )
            else:
                level=11
                screen.fill((0,0,0))
                platforms, goal, hazard, professor_left, professor_right, redbull, projectile, throwable_frequency, speed_throwable = load_level(level)

                x = 100
                y = 650
                speed_y = 0
                ground = True
                energy_boost = False
                professor_speed = 2
                throwables = [pygame.time.get_ticks()]
                walk_frame = 0
                walk_timer = 0

                iris = 0
                game_state = "playing"
                
        if game_state=="credits":
            screen.fill((0,0,0))
            elapsed=pygame.time.get_ticks()-credits_start
            credits_y=800-max(0,elapsed-2000)*0.05
            
            credits=[
                "PROJEKT MOTU",
                "SCHÖDINGERI KASS",
                "",
                "PROGRAMM:",
                "ASKA JA ARTUR",
                "",
                "TÄNUD:",
                "RED BULL",
                "TARTU ÜLIKOOL",
                "MEIE ARMSAD ÕPPEJÕUD",
                "",
                "LÕPP (...?)"
            ]
            
            for i, line in enumerate(credits):
                text = smallfont.render(line, True, (255, 255, 255))
                text_rect = text.get_rect(
                    center=(350, int(credits_y + i * 70))
                )
                screen.blit(text, text_rect)
                
        pygame.display.flip() #protagonist currently has neither a face nor a purpose, but that is a fairly accurate representation of a physics student on a Monday morning.
        await asyncio.sleep(0)
asyncio.run(main())
pygame.quit()