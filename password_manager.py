import os 
import json
import base64
import random
import string
import hashlib
from cryptography.fernet import Fernet
import getpass


DATEI_NAME = "passwoerter.json"
 
def generiereSchluessel(passwort):
   # Aus Masterpasswort den Schlüssel zum verschlüsseln machen
    passwordBytes = passwort.encode()

    hashPassword = hashlib.sha256(passwordBytes)
    hashErgebnis = hashPassword.digest()

    schluessel = base64.urlsafe_b64encode(hashErgebnis)
    return schluessel


def verschluesseln(meineListe, passwort):

    key = generiereSchluessel(passwort)
    f = Fernet(key)

    text = json.dumps(meineListe)

    geheim = f.encrypt(text.encode())

    return geheim.decode()


def entschluesseln(geheimerText, passwort):

    try:
        key = generiereSchluessel(passwort)
        f = Fernet(key)

        klartext = f.decrypt(geheimerText.encode())
        liste = json.loads(klartext.decode())
        return liste

    except:
        return None
 
def passwort_generieren():
    '''
    Erstellt ein ganz zufälliges Passwort mit 12 Zeichen.
    '''
    zeichen = string.ascii_letters + string.digits + "!?"
    passwort = ""
   
    for i in range(12):
        zufall = random.choice(zeichen)
        passwort = passwort + zufall
       
    return passwort
 
def konsole_leeren():
    
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
 
def main():
   
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║        ██████╗  █████╗ ███████╗███████╗██╗    ██╗ ██████╗    ║
    ║        ██╔══██╗██╔══██╗██╔════╝██╔════╝██║    ██║██╔═══██╗   ║
    ║        ██████╔╝███████║███████╗███████╗██║ █╗ ██║██║   ██║   ║
    ║        ██╔═══╝ ██╔══██║╚════██║╚════██║██║███╗██║██║   ██║   ║
    ║        ██║     ██║  ██║███████║███████║╚███╔███╔╝╚██████╔╝   ║
    ║        ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚══╝╚══╝  ╚═════╝    ║
    ║                                                              ║
    ║              ███╗   ███╗ █████╗ ███╗   ██╗ █████╗            ║
    ║              ████╗ ████║██╔══██╗████╗  ██║██╔══██╗           ║
    ║              ██╔████╔██║███████║██╔██╗ ██║███████║           ║
    ║              ██║╚██╔╝██║██╔══██║██║╚██╗██║██╔══██║           ║
    ║              ██║ ╚═╝ ██║██║  ██║██║ ╚████║██║  ██║           ║
    ║              ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝           ║
    ║                                                              ║
    ║           🔐  Sicher  •  Verschlüsselt  •  Zuverlässig       ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    print()
    # Erstmal nach dem Master-Passwort fragen

    haupt_passwort = getpass.getpass("Bitte Master-Passwort eingeben: ")
    
    
    passwort_liste = []
   
    
    if os.path.exists(DATEI_NAME):
        
        with open(DATEI_NAME, "r") as datei:
            inhalt = datei.read()
            if len(inhalt) > 0:
                
                ergebnis = entschluesseln(inhalt, haupt_passwort)
               
                if ergebnis is None:
                    print("FEHLER: Falsches Passwort oder Datei kaputt!")
                    return
                else:
                    passwort_liste = ergebnis
                    print(f"Erfolg! {len(passwort_liste)} Passwörter geladen.")
            else:
                print("Datei war leer, fange neu an.")
    else:
        print("Keine Datei gefunden, fange neu an.")
       
    input("Drücke ENTER um zu starten...")
   
    # Endlosschleife für das Menü -----------------------------------------------------------------------------------
    while True:
        konsole_leeren()
        print("╔══════════════════════════════════════════════════════════════╗")
        print("║                        HAUPTMENÜ                             ║")
        print("╠══════════════════════════════════════════════════════════════╣")
        print("║  1) 🔑 Neues Passwort anlegen                                ║")
        print("║  2) 📋 Alle Passwörter anzeigen                              ║")
        print("║  3) 🔍 Passwort suchen/löschen                               ║")
        print("║  4) 🚪 Beenden                                               ║")
        print("╚══════════════════════════════════════════════════════════════╝")
           
        wahl = input("\n➤ Was möchtest du tun? ")
           
        if wahl == "1":
            konsole_leeren()
            print("╔══════════════════════════════════════════════════════════════╗")
            print("║                    🔑 NEUER EINTRAG                          ║")
            print("╚══════════════════════════════════════════════════════════════╝")
            seite = input("\n➤ Welche Seite/App? ")
            user = input("➤ Benutzername: ")
           
            frage = input("➤ Soll ich ein Passwort ausdenken? (j/n): ")
            if frage == "j":
                pw = passwort_generieren()
                print(f"✓ Generiertes Passwort: {pw}")
            else:
                pw = input("➤ Dein Passwort: ")
               
            
            eintrag = {
            "seite": seite,
            "user": user,
            "passwort": pw
            }
            passwort_liste.append(eintrag)
           
            
            geheim_text = verschluesseln(passwort_liste, haupt_passwort)
            with open(DATEI_NAME, "w") as d:
                d.write(geheim_text)
               
            print("\n✓ Erfolgreich gespeichert!")
            input("\n⏎ Weiter mit ENTER...")
           
        elif wahl == "2":
            konsole_leeren()
            print("╔══════════════════════════════════════════════════════════════╗")
            print("║                   📋 MEINE PASSWÖRTER                        ║")
            print("╚══════════════════════════════════════════════════════════════╝")
            
            if len(passwort_liste) == 0:
                print("\n  (Keine Einträge vorhanden)")
            else:
                print()
                nummer = 1
                for p in passwort_liste:
                    print(f"  [{nummer}] Seite: {p['seite']}")
                    print(f"      User:  {p['user']}")
                    print(f"      Pass:  {p['passwort']}")
                    print("  " + "─" * 58)
                    nummer = nummer + 1
               
            input("\n⏎ Weiter mit ENTER...")
           
        elif wahl == "3":
            konsole_leeren()
            print("╔══════════════════════════════════════════════════════════════╗")
            print("║                      🔍 SUCHEN                               ║")
            print("╚══════════════════════════════════════════════════════════════╝")
            suche = input("\n➤ Suchbegriff (z.B. google): ").lower()
           
            gefunden = False
            for p in passwort_liste:
            
                if suche in p['seite'].lower():
                    print(f"\n✓ Gefunden: {p['seite']} - {p['user']} : {p['passwort']}")
                    gefunden = True
                
                    frage_loeschen = input("\n➤ Diesen Eintrag löschen? (j/n): ")
                    if frage_loeschen == "j":
                        passwort_liste.remove(p)
                        
                        geheim_text = verschluesseln(passwort_liste, haupt_passwort)
                        with open(DATEI_NAME, "w") as d:
                            d.write(geheim_text)
                        print("✓ Gelöscht!")
                        break 
           
            if not gefunden:
                print("\n✗ Nichts gefunden.")
               
            input("\n⏎ Weiter mit ENTER...")
           
        elif wahl == "4":
            konsole_leeren()
            print("╔══════════════════════════════════════════════════════════════╗")
            print("║                    👋 Auf Wiedersehen!                       ║")
            print("╚══════════════════════════════════════════════════════════════╝")
            break
           
        else:
            print("\n✗ Ungültige Eingabe, bitte versuche es erneut.")
            input("\n⏎ Drücke ENTER...")
 
if __name__ == "__main__":
    main()
 