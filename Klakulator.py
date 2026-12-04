valg = input("Vil du gjøre *, /, +, -, ** eller %? ")  #gir valg om regnemåte
print("skriv inn regnestykke:")

tall1=int(input("tall? "))  #velger tall 1
tall2=int(input("tall? "))  #velger tall 2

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