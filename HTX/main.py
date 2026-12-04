def hent_to_tal():
    try:
        a = float(input("Indtast første tal: "))
        b = float(input("Indtast andet tal: "))
    except ValueError:
        print("Du må kun indtaste tal (decimal tilladt).")
        return

    return a, b

def addition():
    print("Du har valgt addition (+)!")

    resultat = hent_to_tal()
    if resultat is None:
        return
    a, b = resultat
    
    print(f"Addition: {a} + {b} = {a+b}")

def subtraktion():
    print("Du har valgt subtraktion (-)!")

    resultat = hent_to_tal()
    if resultat is None:
        return
    a, b = resultat
    
    print(f"Subtraktion: {a} - {b} = {a-b}")

def multiplikation():
    print("Du har valgt multiplikation (*)!")

    resultat = hent_to_tal()
    if resultat is None:
        return
    a, b = resultat
    
    print(f"Multiplikation: {a} * {b} = {a*b}")

def division():
    print("Du har valgt division (/)!")

    resultat = hent_to_tal()
    if resultat is None:
        return
    a, b = resultat

    if b == 0:
        print("Du kan IKKE dividere med 0!") #Brugeren er blokeret fra at dividere med 0
        return
    
    print(f"Division: {a} / {b} = {a/b}")

def potens():
    print("Du har valgt potens (^)!")

    resultat = hent_to_tal()
    if resultat is None:
        return
    a, b = resultat
    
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
