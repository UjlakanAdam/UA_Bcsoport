from Lotto import Lotto
lotto_lista=[]
def fajlbeolvasas():
    f=open("huzasok.txt", "r", encoding="utf-8")
    f.readline
    adatok=f.readlines()
    f.close

    i=0
    while i<len(adatok):
        sor=adatok[i].strip().split("@")
        adat=Lotto(sor[0], sor[1], sor[2], sor [3])
        lotto_lista.append(adat)
        i+=1
        print(adat)
fajlbeolvasas()


def huzasok_szama(lotto_lista):
    i=0
    while i<len(lotto_lista):
        huzasok=lotto_lista[i].szam
        i+=1
    print(huzasok)
    
huzasok_szama()
