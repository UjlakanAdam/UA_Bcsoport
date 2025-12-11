import random
def feladat2():
    lista=[]
    for i in range(1, 8, 1):
        szam=random.randint(-100, 859)
        lista.append(szam)
    print(lista)
    #print("; ".join(lista))
    return lista



def tizzel_oszthatoak_szama(lista):
    i=0
    oszthato=0
    while i<len(lista):
        oszt=lista[i]%10
        if oszt==0:
            oszthato+=1
        i+=1
    print(oszthato)
    return oszthato

def konzol_kiir(oszthato):
    print(f"Tízzel osztható számok száma: {oszthato}")


def fajlba_ir(oszt):
    f=open("vegeremeny.txt,", "w", encoding="utf-8")
    f.write(f"Tízzel osztható számok száma: {oszt}")
    f.close

        



    
