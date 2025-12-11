from Lotto import Lotto

def fajlbeolvasas():
    lotto_lista=[]
    f=open("huzasok.txt", "r", encoding="utf-8")
    f.readline()
    adatok=f.readlines()
    f.close()

    i=0
    while i<len(adatok):
        sor=adatok[i].strip().split("@")
        adat=Lotto(sor[0], sor[1], sor[2], sor [3])
        lotto_lista.append(adat)
        i+=1
        print(adat)
    return lotto_lista



def huzasok_szama(lotto_lista):
    print(f"Húzások száma: {len(lotto_lista)}")



def huzott_szamok_atlaga(lotto_lista):
    atlag_lista=[]
    szam=0
    i=0
    while i<len(lotto_lista):
        if lotto_lista[i].het=="42":
            szam+=lotto_lista[i].szam
            atlag_lista.append(lotto_lista[i])   
        i+=1
    atlag=szam/len(atlag_lista)
    print(atlag)

def legnagyobb_szam(lotto_lista):
    allando=0
    adat=0
    i=0
    while i<len(lotto_lista):
        jelenleg=lotto_lista[i].szam
        if jelenleg>allando:
            allando=jelenleg
            adat=i
        i+=1
    print(f"Az első legnagyobb kihúzott szám értéke: {lotto_lista[adat].ev}, {lotto_lista[adat].ev}-ben, a {lotto_lista[adat].het} héten húzták ki, ez volt a {lotto_lista[adat].huzas}. húzás.")