#Tee ApurahaIterator, joka saa luvut 1->...

#Tee luokka ApurahaAnomus, jolla seuraavat jäsenmuuttujat: Id (käytä tämän luonnisssa
# eo iteraattoria), hakijan nimi ja hakuteksti(kuvaus). Luokalle ei tarvitse tehdä
# get/set -propertyjä.

#Pääohjelman alussa lataat tiedostosta hakemukset.json kaikki hakemukset listaan hakemukset.
# Jos em tiedostoa ei ole, niin hakemus-lista on tyhjä. Kysy sen jälkeen yhden hakemuksen
# tiedot, lisää se listaan, tulosta kaikki hakemukset (hakemus/rivi) ja päätä ohjelma.


import json
import os

class ApurahaIterator:
    def __iter__(self):  #luodaan konstruktori, asettaa 1 aloitusnumeroksi
        self.a = 1

    def __iter__(self):  #tekee luokasta iteraattorin, for silmukoitakin varten
        return self

    def __next__(self):  #antaa seuraavan numeron ja kasvattaa sisäistä laskuria yhdellä
        x = self.a
        self.a += 1
        return x

class ApurahaAnomus:
        def __init__(self, idnumero, hakijanimi, hakuteksti):  #konstruktori, ottaa hakemuksen tiedot parametreinä
            self.idnumero = idnumero  # id n sijaan, jotta oppii helpommin
            self.hakijanimi = hakijanimi
            self.hakuteksti = hakuteksti

            # Muutetaan olio sanakirjaksi, jotta voidaan tallentaa JSON:iin

        def to_dict(self):  #tallentaa parametrit olion jäsenmuuttujiin
            return {
                "idnumero": self.idnumero,
                "hakijanimi": self.hakijanimi,
                "hakuteksti": self.hakuteksti
            }

if __name__ == '__main__' :
    apuraha_iterator = ApurahaIterator () #luodaan olio, numeroiden generoimiseen

    # Lataa hakemukset tiedostosta tai luo tyhjä lista
    hakemukset = []
    try:
        if os.path.exists("hakemukset.json"):  #löytykö tiedosto tällä
            with open("hakemukset.json", "r", encoding="utf-8") as tiedosto:
                data = json.load(tiedosto)  #loadataan json data
                for item in data: #käydään läpi ja luodaan apuraha anomus olioita
                    hakemus = ApurahaAnomus(item["idnumero"], item["hakijanimi"], item["hakuteksti"])
                    hakemukset.append(hakemus)
            print("Hakemukset ladattu tiedostosta.")
        else:
            print("Tiedostoa hakemukset.json ei löytynyt. Aloitetaan tyhjällä listalla.")
    except Exception as e:
        print("Virhe ladattaessa tiedostoa:", e)
        print("Aloitetaan tyhjällä listalla.")

    # Kysy uuden hakemuksen tiedot
    print("\nSyötä uuden hakemuksen tiedot:")
    hakijanimi = input("Hakijan nimi: ")
    hakuteksti = input("Hakuteksti (kuvaus): ")

    # Luo uusi hakemus käyttäen iteraattoria ID:n luomiseen
    uusi_id = next(apuraha_iterator)
    uusi_hakemus = ApurahaAnomus(uusi_id, hakijanimi, hakuteksti)

    # Lisää hakemus listaan appendilla
    hakemukset.append(uusi_hakemus)

    # Tallenna hakemukset takaisin tiedostoon
    try:
        with open("hakemukset.json", "w", encoding="utf-8") as tiedosto:
            hakemukset_dict = [hakemus.to_dict() for hakemus in hakemukset]
            json.dump(hakemukset_dict, tiedosto, ensure_ascii=False, indent=2)
        print("Hakemukset tallennettu tiedostoon.")
    except Exception as e:
        print("Virhe tallennettaessa tiedostoa:", e)

    # Tulosta kaikki hakemukset
    print("\nKaikki hakemukset:")
    for hakemus in hakemukset:
        print("ID:", hakemus.idnumero, ", Hakija:", hakemus.hakijanimi, ", Kuvaus:", hakemus.hakuteksti)

    print("Ohjelma päättyy.")