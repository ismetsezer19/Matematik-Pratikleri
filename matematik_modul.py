#Bu modulü kullanmadan önce math modülünü import ediniz
#30 KASIM 2026

#string olarak bir baslangic_zamani alır 00:00 gibi
#verilen dakika miktarınca yeni saati hesaplar
#ve onu döndürür string tipinde
#parametre olarak verilen veri tipleri yanlış girişlere
#karşı önlem alınmamıştır
# saat_dakika_hesaplayici("00:00",48) -> 0:48
# saat_dakika_hesaplayici("03:12",96) -> 4:48 
                             #:str           #:int 
def saat_dakika_hesaplayici(baslangic_zamani,dakika):
    baslangic_saat,baslangic_dakika = baslangic_zamani.split(":")                                                               baslangic_saat = int(baslangic_saat)                          baslangic_dakika = int(baslangic_dakika)                      durum = True                                                  baslangic_dakika += dakika                                                                                                  while durum:                                                                                                                    if baslangic_dakika < 60 :                                        durum = False                                                 continue                                                  baslangic_saatine_eklenecek_saat = math.floor(baslangic_dakika / 60 )                                                       baslangic_saat += baslangic_saatine_eklenecek_saat            baslangic_dakika = baslangic_dakika - (baslangic_saatine_eklenecek_saat* 60)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              return f"{baslangic_saat}:{baslangic_dakika}"
