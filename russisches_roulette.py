import random
import time

barrel = None
spielerToggle = None
x = random.randint(10, 25)
again=True
grün = ""   #Farben und formattierung löschen für terminals die das nicht unterstützen
rot = ""
violet = ""
cyan = ""
gelb = ""
hellblau = ""
fett = ""
ende = ""

while again:
    print(f"-----------Russisches Roulette-----------\n") #Ganze einleitung und verlosung mit welche lauf man startet
    barrel = random.randint(1, 6)   
    time.sleep(0.5)
    if input("wer beginnt? man weis es gleich (color für den farbigen modus)...").lower() == "color": #auswahl ob farbiger modus oder nicht
        grün = "\033[92m"   #Farben und formattierung für die Ausgabe
        rot = "\033[91m"
        violet = "\033[95m"
        cyan = "\033[96m"
        gelb = "\033[93m"
        hellblau = "\033[94m"
        fett = "\033[1m"
        ende = "\033[0m"
        print("Color Modus aktiviert")

    spielerToggle = random.choice(["A", "B"])[0]
    print(f"Debug: spieler {spielerToggle} fängt an")      #entscheidung wer anfängt (bei verlosung anfängt nicht sich das gehirn rauszupusten)

    def nexterSpieler():     
        global spielerToggle
        if spielerToggle == "A":
            spielerToggle="B"
        else:
            spielerToggle="A"

    for i in range(x):
        nexterSpieler()
        print(f"{gelb}spieler{fett} {spielerToggle}{ende}{gelb} beginnt{ende}", end="\r", flush=True)
        if i > 0: time.sleep(i**2/x/12)                                  # dynamische animation für spannung
        if i+1 == x: time.sleep(random.randrange(1,2))                   # spannung erhöhen bevor es losgeht

    print(f"es fängt{gelb} spieler {fett}{spielerToggle}{ende} an!")
    time.sleep(1.5)

    BulletBarrel = random.randint(1,6)   # wo kugel drinnen ist

    def shoot():             # schuss logik
        global barrel
        print(f"Spieler {spielerToggle} klicke Enter um dir in den kopf zu Schiesen!")
        if input("<Enter>") == "AnanasBanane": # annanas banane easter egg
            return("SecretCode")
        else:
            if BulletBarrel == barrel: 
                print(f"[Spieler {spielerToggle} hat sich in den Kopf geschossen]")
                
                return("tot")
            else:
                print(f"{grün}spieler {spielerToggle} hat überlebt{ende}")
                time.sleep(1)
            if barrel < 6: barrel += 1
            else: barrel = 1

    while True:
        shot = shoot()
        if shot != "tot":
            nexterSpieler()
        elif shot == "SecretCode": 
            nexterSpieler()
        else:
            break
    
    again= input(f"{rot}Spieler {spielerToggle} hat leider Suizig begangen{ende} \nWürden sie ein Trinkgeld geben? ({grün}a: 1048%; b: 300%;{gelb} c: 50%; d: 30%;{rot} e: Ich bin ein egoisticher idiot und will nichts geben{ende})")
    if again == "e": 
        again = False
        print(f"{rot}Gea dohin wou du herkemmen bisch scheis Bifke du!{ende}")
    elif again == "a":
        print(f"{cyan}Danke für das großzügige Trinkgeld!{ende}")
        again = True
    elif again == "b":
        print(f"{violet}Danke für das Trinkgeld!{ende}")
        again = True
    elif again == "c":
        print(f"{gelb}Achsou sou uaner bisch du{ende}")
        again = random.choice([True, False])
        if again: print(f"{gelb}Du hosch Glick kop!{ende}")
        else: print(f"{rot}Schleich di!{ende}")
    elif again == "d":
        print(f"{gelb}Wixer du!{ende}")
        
        if random.random() <= 0.3: 
            again = True
            print(f"{gelb}Du hosch Glick kop!{ende}")
        else: 
            again = False
            print(f"{rot}Verpiss di!{ende}")
    time.sleep(2)