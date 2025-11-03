from colorama import Fore,Back,Style
def topla(sayi1,sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc

def cıkar(sayi1,sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc

def carp(sayi1,sayi2):
    global sonuc
    sonuc=sayi1*sayi2
    return sonuc

def bol(sayi1,sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc

sayi1=int(input("birinci sayıyı giriniz"))
sayi2=int(input("ikinci sayıyı giriniz"))
print("""İŞLEMİ SEÇİNİZ
         1-TOPLA
         2-ÇIKAR
         3-ÇARP
         4-BÖL""")

islem=int(input("işlemi giriniz"))

if islem==1:
    topla(sayi1,sayi2)
elif islem==2:
    cıkar(sayi1,sayi2)
elif islem==3:
    carp(sayi1,sayi2)
else:
    bol(sayi1,sayi2)

print(Style.BRIGHT, Fore.LIGHTMAGENTA_EX, Back.LIGHTBLACK_EX+str(sonuc))

