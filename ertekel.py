def feladat1():
    print("I/A")
    nap=input("Hét napja: ")
    ora=input("Óra neve: ")
    szam=int(input("Értékelés (0-5): "))
    print("\nI/B")
    if szam<1:
        print("Az értékelés nem lehet negatív!")
    elif szam>5:
        print("5 pont feletti értékelés nem elfogadható!")
    else:
        print("Köszönjük az értékelést!")
    print("\nI/C")
    print(f"Összefoglaló: '{nap}', '{ora}', '{szam} érték'")
feladat1()