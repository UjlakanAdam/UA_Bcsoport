class Lotto:
    def __init__(self, huzas, ev, het, szam):
        self.huzas=huzas
        self.ev=ev
        self.het=het
        self.szam=szam

    def __str__(self):
        return f"{self.huzas}, {self.ev}, {self.het}, {self.szam}"
        