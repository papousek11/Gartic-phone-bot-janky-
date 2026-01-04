from PIL import Image
import time
import pyautogui
from math import sqrt
import random
import ast
import cv2
import sys
import keyboard

#time.sleep(5)


#sys.stdout = open("log.txt", "w")


barvicky_ve_hre = [[0,0,0],[255,255,255],[1,116,32],[17,176,60],[176,112,28],[255,193,38],[102,102,102],[170,170,170],[153,0,0],[255,0,19],[153,0,78],[255,0,143],[0,80,205],[38,201,255],[150,65,18],[255,120,41],[203,90,87],[254,175,168]]
dokument = open("instrukce.txt","a")
read_y = 1
read_x = 1
nuber_of_read = 1
max = (260,144)
predchozi_radek = []

obraz = Image.open("temp.png")
obraz = obraz.resize(max)
obraz.save("temp_144p.png")

temp_obrazek = Image.open("temp_144p.png")
pyautogui.PAUSE = 0.001


def nejblizsi_barva(rgb):
    r, g, b = rgb
    rozdil_barvy = []
    for barva in barvicky_ve_hre:
        cr, cg, cb = barva
        jina_barva = sqrt((r - cr)**2 + (g - cg)**2 + (b - cb)**2)
        rozdil_barvy.append((jina_barva, barva))
    return min(rozdil_barvy)[1]


def faster_read():
    open("instrukce_F.txt", "w").close()
    instrukce_ori = open("instrukce.txt")
    instrukce = open("instrukce_f.txt","a")
    global predchozi_radek
    pocitadlo = 0
    for x in range(40000):
        radek_read = instrukce_ori.readline()
        if(radek_read == "konec\n"):
            if pocitadlo < 260:
                #instrukce.writelines(predchozi_radek)
                print("d")
            else:
            
                continue
        if(radek_read):
            print(radek_read)
        else:
            break
        if(predchozi_radek == radek_read):
            pocitadlo = pocitadlo + 1
            predchozi_radek = radek_read
            print(pocitadlo)
        elif pocitadlo != 0 or str(radek_read) == "konec\n":
            instrukce.writelines(predchozi_radek)
            #instrukce.writelines("\n")
            instrukce.writelines("drzet")
            instrukce.writelines("\n")
            instrukce.writelines(str(pocitadlo))
            instrukce.writelines("\n")
            pocitadlo = 0
        else:
            instrukce.writelines(radek_read)
            #instrukce.writelines("\n")
            predchozi_radek = radek_read
        


def writin_faster():  
    g = open("instrukce_f.txt")
    odci_test = 260
    gex = 8
    barva_counter = 1
    move_x = 0
    move_y = 0
    roh_barev1 = pyautogui.locateCenterOnScreen("cent1.png")
    roh_barev2 = pyautogui.locateCenterOnScreen("cent2.png")
    roh_barev1_x, roh_barev1_y = roh_barev1
    roh_barev2_x, roh_barev2_y = roh_barev2
    misto = pyautogui.locateCenterOnScreen("detect.png")
    misto_x, misto_y = misto
    misto2 = pyautogui.locateCenterOnScreen("detect2.png")
    misto2_x, misto2_y = misto2
    pohyb_x = misto2_x - misto_x
    delka_x = pohyb_x
    pohyb_x = pohyb_x /260
    mezi = []
    print(pohyb_x)
    print(delka_x)
    region_snimku = (int(roh_barev1_x),int(roh_barev1_y),int(roh_barev2_x),int(roh_barev2_y))
    snimek = pyautogui.screenshot(region=region_snimku)
    moveto_x = misto_x 
    spravny_pixel = 0
    lok_bila = pyautogui.locateCenterOnScreen("walter.png",confidence=0.9)
    s = 15000
    for s in range(s):
        nalezeno = False
        if keyboard.is_pressed("space"):
            break
        if(move_x <= 260):
            rgbs = []
            rgbs = g.readline()
            print(rgbs)
            if (rgbs == "drzet\n"):
                
                plus_sour = g.readline()
                plus_sour = int(plus_sour)
                if(move_x + plus_sour > 260):
                    kolik_zbyva = 260 - move_x
                    misto_y = misto_y + pohyb_x
                    moveto_x = moveto_x - delka_x - pohyb_x
                    pyautogui.mouseUp(button="left")
                    pyautogui.moveTo(moveto_x,misto_y+1)
                    move_x = 0
                    print(kolik_zbyva,"zbyva")
                    
                
                pyautogui.mouseUp(button="left")
                print(str(plus_sour))
                print(pohyb_x)
                print(plus_sour)
                mezihodnota = plus_sour * pohyb_x
                moveto_x = moveto_x + mezihodnota
                pyautogui.PAUSE = 0.05
                pyautogui.mouseDown(button="left")
                time.sleep(0.00001)
                pyautogui.moveTo(moveto_x,misto_y+1)
                pyautogui.PAUSE = 0.001
                pyautogui.mouseUp(button="left")
                s = s - plus_sour
                move_x =  move_x  + plus_sour
                print(move_x,"holdin")
                
                continue
            if rgbs:
                mezi = ast.literal_eval(rgbs)
                cisty_rgbs = tuple(mezi)
            else:
                cisty_rgbs = (255,255,255)
            print(cisty_rgbs)
            s = s - 1
            move_x = move_x +1
            print(move_x,"clickin")
            barva_counter = barva_counter + 1
            moveto_x = moveto_x + pohyb_x
            
            
            pos_x = 1
            pos_y = 1
            for x in  range(round(snimek.width/15)):
                #print(x)
                if nalezeno:
                        break
                for y in range(round(snimek.height/15)):
                    pos_x = pos_x + 1
                    
                    pos_test = x*15,y*15
                    test = 1,1
                    #print(snimek.getpixel(pos_test))
                    #print(pos_test)
                    if(cisty_rgbs == (255,255,255)):
                        #pyautogui.moveTo()
                        pyautogui.leftClick(lok_bila)
                        nalezeno = True
                        break
                    elif(snimek.getpixel(pos_test)[:3] == cisty_rgbs):
                        pozica_cursor = x*15 + roh_barev1_x, y*15 + roh_barev1_y
                        
                        spravny_pixel = spravny_pixel + 1
                        if spravny_pixel == 1:
                            #pyautogui.moveTo(r)
                            pyautogui.leftClick(pozica_cursor)
                            x = snimek.width
                            y = snimek.height
                            spravny_pixel = 0
                            nalezeno = True
                            break
                    
            #pyautogui.moveTo()
            pyautogui.leftClick(moveto_x,misto_y+1)
           
        else:
            gex = 10
            misto_y = misto_y + pohyb_x
            moveto_x = misto_x
            pyautogui.leftClick(moveto_x,misto_y+1)
            move_x = 0


def writin():  
    g = open("instrukce.txt")
    odci_test = 260
    gex = 8
    barva_counter = 1
    move_x = 0
    move_y = 0
    roh_barev1 = pyautogui.locateCenterOnScreen("cent1.png")
    roh_barev2 = pyautogui.locateCenterOnScreen("cent2.png")
    roh_barev1_x, roh_barev1_y = roh_barev1
    roh_barev2_x, roh_barev2_y = roh_barev2
    misto = pyautogui.locateCenterOnScreen("detect.png")
    misto_x, misto_y = misto
    misto2 = pyautogui.locateCenterOnScreen("detect2.png")
    misto2_x, misto2_y = misto2
    pohyb_x = misto2_x - misto_x
    delka_x = pohyb_x
    pohyb_x = pohyb_x /260
    mezi = []
    print(pohyb_x)
    print(delka_x)
    snimek = pyautogui.screenshot(region=(roh_barev1_x,roh_barev1_y,roh_barev2_x,roh_barev2_y))
    moveto_x = misto_x 
    spravny_pixel = 0
    lok_bila = pyautogui.locateCenterOnScreen("walter.png")
    for s in range(37350):
        nalezeno = False
        if(move_x != odci_test):
            rgbs = []
            rgbs = g.readline()
            print(rgbs)
            if rgbs:
                mezi = ast.literal_eval(rgbs)
                cisty_rgbs = tuple(mezi)
            else:
                cisty_rgbs = (255,255,255)
            print(cisty_rgbs)
            
            barva_counter = barva_counter + 1
            moveto_x = moveto_x + pohyb_x
            
            
            pos_x = 1
            pos_y = 1
            for x in  range(round(snimek.width/15)):
                #print(x)
                if nalezeno:
                        break
                for y in range(round(snimek.height/15)):
                    pos_x = pos_x + 1
                    
                    pos_test = x*15,y*15
                    test = 1,1
                    #print(snimek.getpixel(pos_test))
                    #print(pos_test)
                    if(cisty_rgbs == (255,255,255)):
                        #pyautogui.moveTo()
                        pyautogui.leftClick(lok_bila)
                        nalezeno = True
                        break
                    elif(snimek.getpixel(pos_test)[:3] == cisty_rgbs):
                        pozica_cursor = x*15 + roh_barev1_x, y*15 + roh_barev1_y
                        
                        spravny_pixel = spravny_pixel + 1
                        if spravny_pixel == 1:
                            #pyautogui.moveTo(r)
                            pyautogui.leftClick(pozica_cursor)
                            x = snimek.width
                            y = snimek.height
                            spravny_pixel = 0
                            nalezeno = True
                            break
                    
            #pyautogui.moveTo()
            pyautogui.leftClick(moveto_x,misto_y+1)
            
            move_x = move_x +1
        else:
            gex = 10
            misto_y = misto_y + pohyb_x
            moveto_x = moveto_x - delka_x 
            move_x = 0
            
    

def readin():
    global read_y
    global read_x
    global nuber_of_read
    global dokument
    do_dokument = ""
    open("instrukce.txt", "w").close()
    
    for x in range(37036):
        if(read_x == 259):
            read_x = 1
            read_y = read_y + 1
            dokument.writelines("[255,255,255]")
            dokument.writelines("\n")
            dokument.writelines("konec")
            dokument.writelines("\n")
        else:
            read_x = read_x + 1
    
        read = (read_x, read_y)
        hodnota_pixelu = list(temp_obrazek.getpixel(read)[:3])
        print(hodnota_pixelu)
        hodnota_pixelu = nejblizsi_barva(hodnota_pixelu)
        print(hodnota_pixelu)
        do_dokument = str(hodnota_pixelu)
        dokument.writelines(do_dokument)
        dokument.writelines("\n")
        print(read_x, read_y)   
    faster_read()
    
    
    
a = ""
a = input()
if a == "compile":
    readin()
elif a == "tisk":
    writin_faster()
#writin_faster()
#writin()
#readin()    
#faster_read()

    
    
    
    
    
