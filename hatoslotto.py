from Lotto import Lotto
def fajlbeolvasas():
    f=open("huzasok.txt", "r", encoding="utf-8")
    f.readline
    szamok=f.readlines
    f.close

    i=0
    while i<len(szamok):
        sor=szamok[i].strip().split("@")