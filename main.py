import ertekel
import sorozat
import hatoslotto

ertekel.feladat1()

lista=sorozat.feladat2()
oszt=sorozat.tizzel_oszthatoak_szama(lista)
sorozat.konzol_kiir(oszt)
sorozat.fajlba_ir(oszt)

lotto_lista=hatoslotto.fajlbeolvasas()
hatoslotto.huzasok_szama(lotto_lista)
hatoslotto.huzott_szamok_atlaga(lotto_lista)
hatoslotto.legnagyobb_szam(lotto_lista)