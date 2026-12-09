while True:
    valg = input("Vil du gjøre *, /, +, -, ** eller %? (ferdig får å avslutte) ")  #gir valg om regnemåte

    if valg== "ferdig":
        break  #avslutter programmet hvis man skriver inn ferdig

    print("skriv inn regnestykke:")

    tall1=float(input("tall? ")) #velger tall 1
    tall2=float(input("hva vil du", valg "med det?")) #velger tall 2


    if valg == ("*"):
        print(tall1*tall2)  #ganger tall1 med tall2
    
    elif valg == ("/"):
        print(tall1/tall2)  #deler tall1 med tall2

    elif valg == ("+"):
        print(tall1+tall2)  #plusser tall1 med tall2

    elif valg == ("-"):
        print(tall1-tall2)  #minus tall1 med tall2

    elif valg == ("**"):
        print(tall1**tall2) #potens tall1 med tall2

    elif valg == ("%"):
        print(tall1 * tall2 / 100)  #finne prosent tall1 med tall2


    else:
        print("Ugyldig valg, prøv igjen.")  #hvis man skriver inn noe annet enn *, /, +, -, ** eller %
