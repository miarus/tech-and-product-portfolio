#Tee  luokka Opiskelija, jossa on kaksi jäsenmuuttujaa:
# ryhmäid ja opiskelijanro. Ryhmäid kertoo sen ryhmän id:n, johon opiskelija kuuluu.

#Toteuta opiskelijan sitominen ryhmään käyttäen Iterator-luokkaa.
#"Eli käytössä on 4 ryhmää ja jokaisessa voi olla max 3 opiskelijaa."
 #Näillä on siis sama ryhmäid. Ohjelma laittaa uuden opiskelijan ensimmäiseen ryhmään"
#(1 -> 4), jossa on tilaa. Kun ryhmät ovat täynnä, niin opiskelijaa ei saa luoda.
# Iterator saa siis arvot 1,1,1,2,2,2,3,3,3,4,4,4,5 (5 == ryhmät täynnä))

#Generoi pääohjelmassa listaan tarvittava määrä opiskelijoita (esim listaan) ja
# tulosta lopuksi ne siten, että ei ole enempää kuin 12.

class Opiskelija:
    def __init__(self, ryhmanumero, opisknro):
        self.ryhmanumero = ryhmanumero  #id n sijaan, jotta oppii helpommin
        self.opisknro = opisknro


class RyhmaJakaja:  #iteratorin sijaan, jotta oppii paremmin
    def __init__(self):
        self.ryhma1_opiskelijoita = 0  #
        self.ryhma2_opiskelijoita = 0
        self.ryhma3_opiskelijoita = 0
        self.ryhma4_opiskelijoita = 0

    def __iter__(self):
        return self

    def __next__(self):  #kutsutaan nextiä eli jakajaa opiskelijoille ryhmiin

        if self.ryhma1_opiskelijoita < 3:
            self.ryhma1_opiskelijoita += 1
            return 1

        if self.ryhma2_opiskelijoita < 3:
            self.ryhma2_opiskelijoita += 1
            return 2

        if self.ryhma3_opiskelijoita < 3:
            self.ryhma3_opiskelijoita += 1
            return 3

        if self.ryhma4_opiskelijoita < 3:
            self.ryhma4_opiskelijoita += 1
            return 4

            # Jos tänne asti, kaikki ryhmät täynnä
        return 5  # 5 = "ei tilaa"

    # OSA 3: Pääohjelma (main)
if __name__ == '__main__':
        print("=== OPISKELIJOIDEN JAKAMINEN RYHMIIN ===")

        # Luo ryhmäjako-kone, eli kutsu classia RyhmäJakaja ja tee siitä olio nimeltä ryhm. kone
        ryhmajako_kone = RyhmaJakaja()  #eli käskyttää tekemään jotain jakajalle, eli tekee koneen

        # Lista johon kerätään opiskelijat
        kaikki_opiskelijat = []

        # Aloita opiskelijanumerointi ykkösestä
        opisknro = 1

        while True:  #jaa opiskelijoita ryhmiin

            # Kysy koneelta: mihin ryhmään seuraava opiskelija?
            mihin_ryhmaan = next(ryhmajako_kone)

            # Jos kone vastaa 5, se tarkoittaa "ei tilaa"
            if mihin_ryhmaan == 5:
                print("Kaikki ryhmät täynnä! Ei voi luoda lisää opiskelijoita.")
                break

                # Luo uusi opiskelija ja laita hänet siihen ryhmään
            uusi_opiskelija = Opiskelija(opisknro, mihin_ryhmaan)
            kaikki_opiskelijat.append(uusi_opiskelija)

            print("Luotiin opiskelija", opisknro, "-> ryhmä", mihin_ryhmaan)

            # Seuraava opiskelija saa seuraavan numeron
            opisknro += 1

        print("\n=== LOPPUTULOS ===")
        print("Luotiin yhteensä", len(kaikki_opiskelijat), "opiskelijaa")

        # Tulosta opiskelijat ryhmä kerrallaan

        for ryhma_nro in [1, 2, 3, 4]:
            print("\nRyhmä", ryhma_nro, "opiskelijat:")

            # Etsi kaikki tämän ryhmän opiskelijat
            for opiskelija in kaikki_opiskelijat:
                if opiskelija.ryhmanumero == ryhma_nro:
                    print("  - Opiskelija", opiskelija.opisknro)
