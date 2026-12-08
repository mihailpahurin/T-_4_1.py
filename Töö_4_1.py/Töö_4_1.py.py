#1
nimed = ["Anna", "Mari", "Juhan", "Anna", "Mari", "Kati"]
uued_nimed = []
for nimi in nimed:
    if nimi not in uued_nimed:
        uued_nimed.append(nimi)
print(uued_nimed)

#2
vanused = [15, 18, 20, 16, 25, 14]
print(vanused)
print("Suurim vanus:", max(vanused))
print("Väiksed vanus:", min(vanused))
print("Vanuste summa:", sum(vanused))
print("Keskmine vanus:", sum(vanused) / len(vanused))

#6
import random
vastused = ["Jah, kindlasti!", "jah!", "Võib-olla!", "Ei!"]
küsimus = str(input("Esita küsimus: "))
vastus = random.choice(vastused)
print(vastus)

#8
nimi=[]
for i in range(4):
    n=str(input("sisesta 4 nimi:"))
    nimi.append(n)
nimi.sort()
print("Nimed tähestiku järjekorras:", nimi)
print("Viimasena lisatud nimi:", nimi[-1])

#16
sisnimi=str(input("sisesta nimi: "))
sisnimi.isalpha()
print("tere", sisnimi.capitalize())
arv=len(sisnimi)
print("tähed nimes: ",arv)
taishaalikud = "aeiouõäöü"
taishaalikuid = 0
kaashaalikuid = 0
for taht in sisnimi.lower():
        if taht in taishaalikud:
            taishaalikuid += 1
        else:
            kaashaalikuid += 1
print("Täishäälikuid:", taishaalikuid)
print("Kaashäälikuid:", kaashaalikuid)
tahed = sorted(set(sisnimi.lower()))
print("Tähed tähestiku järjekorras:", tahed)




