class Lotto:
    def __init__(self, huzas, ev, het, szam:int):
        self.huzas=huzas
        self.ev=ev
        self.het=het
        self.szam=int(szam)

    def __str__(self):
        return f"{self.huzas}, {self.ev}, {self.het}, {self.szam}"
        