#Tutustu lambdan käyttöön filter ja map -funktioiden kanssa.
# Ne ovat erittäin käteviä listojen kanssa, kun listoista tehdään osalistoja
# tietyillä ehdoilla tai lista arvot halutaan muuttaa uuteen listaan.

#Toteuta Pythonilla kaksi toimintoa käyttäen filter ja map -funktioita ja lambdaa.

#Ensimmäisessä (filter) käyt listassa olevat merkkijonot läpi ja luot uuden listan,
# jossa on ne tekstit, jotka esiintyvät  merkkijonomuttujassa mjono


#Toisessa (map) on listassa Celsius-lämpötiloja. Luo uusi lista, jossa on
# samat lämpötilat Fahrenheit-asteikolla. Celcius->Fahrenheit -muunnoksen kaava
# löytyy varmasti netistä


# Lista erilaisista mehuista
mehut = ["Appelsiini", "makeamjono", "Omena-banaani", "soramjono", "Mango", "Omena", "Päärynä"]

etsittava = "mjono"

#filter funktion käyttö

mjono = list(filter(lambda mehu: etsittava in mehu, mehut))

# Tulostetaan suodatetut sanat
print("Mjonon sisältävät mehut: ") #erikseen printi stringeille ja listalle, ei voi plussata samalle riville

print(mjono)


#map tehtävä

# Lista jääkaapin lämpötiloista Celsius-asteina
lampotilat_c = [2.0, 4.0, 5.5, 6.0]

# Muutetaan Celsius-lämpötilat Fahrenheit -asteiksi: F = C  * 9/5 + 32
fahrenheit_lista = list(map(lambda c: c * 9/5 + 32, lampotilat_c))


print("\nCelsius → Fahrenheit:")
print(fahrenheit_lista)