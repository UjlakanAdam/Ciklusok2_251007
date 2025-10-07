import random

"""1. generálj 10 db véletlen számot 20 és 100 között(100-at is letudja generálni)! A generált számokat írd ki a képernyőre!"""


def veletlen():
    i=1
    while (i<=10):
        """ez a ciklus 9x fog lefutni"""
        vel=random.randint(20,100)# 0 és 1 között generál számokat
        """0-t le tudja generálni, de az 1-et sose 
            [0,1) +20
            [20, 21)
            [0,1)*100
            [0, 100)
            [0,1)*81+20]
            [20, 101)"""
        print(vel)
        i+=1
    print(i)

veletlen()

"""generálj 20 db érmedobást! Írd ki egy,ás mellé az értékeket!"""

def erme():
    i=0
    fej_db=0
    iras_db=0
    while(i<20):
        
        dobas=random.randint(0,1)
        if dobas==0:
            print("Fej", end=(", "))
            fej_db+=1
        else:
            print("Írás", end=(", "))
            iras_db+=1
        i+=1
    print(",end=\n")
    print(f"fejek száma: {fej_db}")
    print(f"Írás száma: {iras_db}")
erme()




"""téli napi hőmérséklet adatokat generálj, 88 nap van, -60. 15 fok között, 
hány napon volt fagypont felett a hőmérséklet
mekkora volt átlagos hőmérséklet télen, 
melyik volt az a nap, amikor a legnagyobb volt a hőingás"""

def homerseklet():
    i=0
    ossz=0
    fagypont=0
    elozo_hom=0
    homerseklet=0
    max_kulonbseg=0
    elozo_hom=homerseklet
    
    while(i<88):
        elozo_hom=homerseklet
        homerseklet=random.randint(-60, 15)
        k_akt=abs(homerseklet-elozo_hom)
        if (k_akt>max_kulonbseg):
            max_kulonbseg=k_akt

        print(homerseklet,end=(", "))
        if (homerseklet>=0):
            fagypont+=1
        i+=1
        ossz+=homerseklet
    print(f"Ennyiszer volt fagypont felett: {fagypont}")
    print(f"Átlagos hőmérséklet: {ossz/88}")
    print(f"Legnagyobb hőingadozás: {max_kulonbseg}")
homerseklet()



