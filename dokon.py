nomi=input("Mahsulot nomini kiriting: ")
narx=float(input("Mahsulot narxini kiriting: "))
soni=int(input("Mahsulot sonini kiriting: "))
nomi2=input("2-Mahsulot nomini kiriting: ")
narx2=float(input("2-Mahsulot narxini kiriting: "))
soni2=int(input("2-Mahsulot sonini kiriting: "))
pul=int(input("Qancha pul berasiz: "))

jami1=narx*soni
jami2=narx2*soni2
jami=jami1+jami2
chegirma=jami*0.1
jami_narx=jami-chegirma
qaytim=pul-jami_narx

print("-------CHEK-----")
print("Mahsulot nomi", nomi)
print("Jami:", jami1)
print("2-Mahsulot nomi", nomi2)
print("2-jami:", jami2)
print("Umumiy jami:", jami)
print("Chegirma (10%):", chegirma)
print("To'lanishi kerak:", jami_narx)
print("Berilgan pul:", pul)
print("Qaytim:", qaytim)
print("11.12.2026-yil")
print("Karzinka")
