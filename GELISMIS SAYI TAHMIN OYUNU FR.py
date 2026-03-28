import random

skorlar=[]
toplam_skor=0
gizli=random.randint(1,10)

print("bonjur devlopé nombre joue ¤")

for tur in range(5):
   try:
       tahmin = int(input(f"{tur+1}.tur_tahminin: "))
       if tahmin == gizli:
           print("dogru cevap ")
           skorlar.append(10)
           toplam_skor += 10
           break
       else:
           print("yanlis cevap ")
           skorlar.append(-3)
           toplam_skor -= 3
           
   except:
        print("lutfen tahmininizi girin sayinizi yazin: ")
        skorlar.append(0)
        
print("oyun bitti")
print("gizli sayi:",gizli)
print("tur skorlarin:",skorlar)
print("toplam skor:",toplam_skor)
print("en yuksek tur rekoru:",max (skorlar))    

        