#1.Kordustega nimed 🔁
#Antud on loend, kus nimed korduvad. Koosta programm, mis väljastab nimed ilma kordusteta.


nimed = ["Anna", "Mari", "Juhan", "Anna", "Mari", "Kati"]
uued_nimed = []
for nimi in nimed:
    if nimi not in uued_nimed:
        uued_nimed.append(nimi)
print(uued_nimed)

#2. Vanused 🎂
#Koosta vanuste loend ja leia:
vanused = [15, 18, 20, 16, 25, 14]
print(vanused)
print("Suurim vanus:", max(vanused))
print("Väiksed vanus:", min(vanused))
print("Vanuste summa:", sum(vanused))
print("Keskmine vanus:", sum(vanused) / len(vanused))

#6. Jah/Ei vastus 🎱
#Koosta loend vastustega: „Jah, kindlasti!“, „Jah!“, „Võib-olla!“, „Ei!“. Programm annab kasutaja küsimusele juhusliku vastuse.
import random
for i in range(10):
    vastused = ["Jah, kindlasti!", "jah!", "Võib-olla!", "Ei!"]
    küsimus = str(input("Esita küsimus: "))
    vastus = random.choice(vastused)
    print(vastus)

#8. Nimed 👥

#Küsi kasutajalt viis nime.
#Salvesta nimed loendisse ja kuva need tähestiku järjekorras.
#Kuva viimasena lisatud nimi.
#Lisa võimalus nimekirjas olevaid nimesid muuta ✍️
nimi=[]
for i in range(4):
    n=str(input("sisesta 4 nimi:"))
    nimi.append(n)
nimi.sort()
print("Nimed tähestiku järjekorras:", nimi)
print("Viimasena lisatud nimi:", nimi[-1])

#16. Nime kontroll 👤
#Programm peab:
#kontrollima, et nimes on ainult tähed ✔️
#kuvama tervituse, kus nimi algab suure tähega 😊
#loendama tähed, täishäälikud ja kaashäälikud,
#kuvama nime tähed tähestiku järjekorras ja ilma kordusteta 🔤
while True:
    sisnimi=str(input("sisesta nimi: "))
    if sisnimi.isalpha():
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
        break
    else:
        print("ei tohi sisestata numbrid")







