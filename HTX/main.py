def hent_to_tal():
    while True:
        try:
            a = float(input("Indtast første tal: "))
            break
        except ValueError:
            print("Du må kun indtaste tal (decimal tilladt).")

    while True:
        try:
            b = float(input("Indtast andet tal: "))
            break
        except ValueError:
            print("Du må kun indtaste tal (decimal tilladt).")

    return a, b

def addition():
    print("Du har valgt addition (+)!")
    a, b = hent_to_tal()
    print(f"Addition: {a} + {b} = {a+b}")

def subtraktion():
    print("Du har valgt subtraktion (-)!")
    a, b = hent_to_tal()
    print(f"Subtraktion: {a} - {b} = {a-b}")

def multiplikation():
    print("Du har valgt multiplikation (*)!")
    a, b = hent_to_tal()
    print(f"Multiplikation: {a} * {b} = {a*b}")

def division():
    print("Du har valgt division (/)!")
    a, b = hent_to_tal()

    if b == 0:
        print("Du kan IKKE dividere med 0!") #Brugeren er blokeret fra at dividere med 0
        return
    
    print(f"Division: {a} / {b} = {a/b}")

def potens():
    print("Du har valgt potens (^)!")
    a, b = hent_to_tal()
    print(f"Potens: {a} ^ {b} = {a**b}")

def menu():
    while True: #Lavet til et loop, i stedet for at funktionen kaldte sig selv (rekursion!! :O)
        print() #Printer en tom linie
        print("-----")
        print("Menu:")
        print("-----")
    
        print("1: Addition (+)")
        print("2: Subtraktion (-)")
        print("3: Multiplikation (*)")
        print("4: Division (/)")
        print("5: Potens (^)")
        print("")
        print("6: afslut")
        valg = input("Indtast dit valg: ")
        print()
    
        if valg == "1":
            addition()
        elif valg == "2":
            subtraktion()
        elif valg == "3":
            multiplikation()
        elif valg == "4":
            division()
        elif valg == "5":
            potens()
        elif valg == "6":
            print("Afslutter! ses!")
            break #Her bryder vi ud af while-loopet, som stopper programmet
        else:
            print("     Forkert valg... prøv igen")

        input("\nTryk 'enter' for at fortsætte til næste operation... ")


#Alt ovenstående kode er defineret i funktioner, så det her er faktisk det eneste der bliver kørt:
print("------------------------------------")
print("   Velkommen til regneprogrammet!")
print("------------------------------------")
menu()

#Forbedringer:
#- Har decimal tal
#- Har flere operationer
#- Undgår rekursion og bruger while loop
#- Fanger fejl-input før det kan crashe programmet
#- Lagde ofte-brugt-kode, som at hente to tal, ind i en hjælper-funktion
#- Tror det er det hele :)
