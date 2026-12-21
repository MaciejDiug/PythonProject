def czy_pelnoletni(wiek):
    return wiek >= 18

def sprawdz_logowanie(login, haslo):
    if login == "tester" and haslo == "abc123":
        return True
    else:
        return False

def rabat(cena):
    if cena >= 100:
        return 10
    else:
        return 0

def czy_jest_produkt(produkty, produkt):
    return produkt in produkty

def czy_poprawne_haslo(haslo):
    return len(haslo) >= 8

def czy_cena_poprawna(cena):
    return cena > 0 and cena <= 1000

def czy_aktywny(login, aktywny):
    return login == "tester" and aktywny == True

def podziel(a, b):
    return a / b

def czy_mozna_zarejestrowac(login, wiek):
    return login != "" and wiek >= 18


def czy_haslo_poprawne(haslo):
    return len(haslo) >= 8

def podziel(a, b):
    return a / b

def sprawdz_wiek(wiek):
    if wiek < 0:
        raise ValueError("Wiek nie może być ujemny.")
    return wiek >= 18

def logowanie(login, haslo):
    if login == "" or haslo == "":
        return "Puste dane"
    if login == "tester" and haslo == "abc123":
        return "Sukces"
    return "Błędne dane"


def czy_cena_poprawna(cena):
    return cena > 0 and cena <= 1000


def dodaj(a, b):
    return a + b

def czy_pelnoletni(wiek):
    return wiek >= 18


def sprawdz_logowanie(login, haslo):
    return login == "tester" and haslo == "abc123"


def czy_poprawny_wiek(wiek):
    return wiek >= 18


def dodaj(a, b):
    return a + b


def czy_pelnoletni(wiek):
    return wiek >= 18


def sprawdz_logowanie(login, haslo):
    return login == "tester" and haslo == "abc123"


def czy_cena_poprawna(cena):
    return cena > 0 and cena <= 1000


def sprawdz_wiek(wiek):
    if wiek < 0:
        raise ValueError("Wiek nie może byc ujemny")
    return wiek >= 18


def dodaj(a, b):
    return a + b


def czy_pelnoletni(wiek):
    return wiek >= 18

def sprawdz_logowanie(login, haslo):
    return login == "tester" and haslo == "abc123"

def dodaj(a, b):
    return a + b

def znajdz_produkt(nazwa, szukany_tekst):
    return szukany_tekst.lower() in nazwa.lower()

def oblicz_sume(ceny):
    return sum(ceny)

def czy_email_poprawny(email):
    if "@" not in email:
        return False
    czesc_po_malpie = email.split("@")[1]
    return "." in czesc_po_malpie

def czy_status_poprawny(status):
    dozwolone_statusy = ["nowe", "wysłane", "dostarczone"]
    return status in dozwolone_statusy

def czy_moze_probowac(liczba_prob):
    return liczba_prob >= 0 and liczba_prob < 3


def policz_dostepne_produkty(stany):
    licznik = 0
    for stan in stany:
        if stan > 0:
            licznik += 1
    return licznik


def utworz_status_raportu(liczba_testow, liczba_bledow):
    if liczba_testow > 0 and liczba_bledow == 0:
        return "OK"
    return "BŁĄD"



def czy_plik_jest_pdf(nazwa):
    return nazwa.lower().endswith(".pdf")


def policz_bledy(logi):
    licznik = 0

    for log in logi:
        if log.startswith("ERROR:"):
            licznik += 1
    return licznik


def nieprzeczytane_powiadomienia(powiadomienia):
    wynik = []

    for powiadomienie in powiadomienia:
        if powiadomienie["przeczytane"] == False:
            wynik.append(powiadomienie["tekst"])

    return wynik


def sprawdz_id(identyfikator):
    if not isinstance(identyfikator, int):
        raise TypeError("ID musi być liczbą całkowitą")

    if identyfikator <= 0:
        raise ValueError("ID musi być większe od zera")

    return True


def czy_rezerwacja_poprawna(miejsca):
    return miejsca >= 1 and miejsca <= 5




def utworz_raport(wykonane, udane):
    if udane > wykonane:
        raise ValueError
    return {
        "wykonane": wykonane,
        "udane": udane,
        "nieudane": wykonane - udane
    }




def pobierz_nazwe(dane):
    if "nazwa" not in dane:
        raise ValueError("Brak nazwy")

    return dane["nazwa"]





def oblicz_skutecznosc(udane, wszystkie):
    if wszystkie <= 0:
        raise ValueError("Liczba testów musi być dodatnia")

    return udane / wszystkie * 100




def sprawdz_plik(nazwa):
    if not nazwa.endswith(".csv") and not nazwa.endswith(".CSV"):
        raise ValueError("Nieprawidłowy format")

    return True


def czy_konto_zablokowane(liczba_prob):
    if liczba_prob >= 3:
        return True
    else:
        return False


def oblicz_rabat(cena):
    if cena >= 200:
        return cena * 0.10
    else:
        return 0


def czy_email_poprawny(email):
    return "@" in email and "." in email



def czy_dostepny(stan_magazynu):
    return stan_magazynu > 0


def wykonaj_przelew(kwota):
    if kwota <= 0:
        raise ValueError("Kwota musi być większa od zera")

    return "Przelew wykonany"



def policz_bledy(logi):
    licznik = 0

    for log in logi:
        if "ERROR" in log:
            licznik += 1

    return licznik





def oblicz_cene_koncowa(cena, klient_vip):
    if cena < 0:
        raise ValueError("Kwota musi być większa od zera")
    elif klient_vip:
        return cena * 0.80
    else:
        return cena



def sprawdz_haslo(haslo):
    if len(haslo) < 8:
        raise ValueError
    else:
        return True



def czy_mozna_zrealizowac_zamowienie(stan_magazynu, płatność_opłacona):
    if stan_magazynu > 0 and płatność_opłacona:
        return True
    else:
        return False




def utworz_status(liczba_testow, liczba_bledow):
    if liczba_testow > 0 and liczba_bledow <= 0:
        return "OK"
    elif liczba_testow == 0:
        return "BRAK DANYCH"

    return "BŁĄD"




def zarejestruj_uzytkownika(login, wiek):
    if len(login) < 5:
        raise ValueError("Login jest za krótki")

    if wiek < 18:
        return False

    return True




def oblicz_rabat(cena):
    if cena > 200:
        return cena * 0.10
    if cena == 200:
        return 20
    return 0










def oblicz_koszt_dostawy(wartosc, ekspresowa):
    if wartosc >= 200:
        return 0

    if ekspresowa:
        return 20

    return 10






def oblicz_wartosc_koszyka(cena, liczba_sztuk):
    if cena < 0 or liczba_sztuk < 0:
        raise ValueError("Nieprawidłowe dane")

    return cena * liczba_sztuk








def czy_odpowiedz_poprawna(odpowiedz):
    return odpowiedz["status"] == 200 and "dane" in odpowiedz




def czy_mozna_zarezerwowac(miejsca_wolne, liczba_osob):
    if liczba_osob <= miejsca_wolne and miejsca_wolne >= 1 and liczba_osob >= 1:
        return True

    return False




def czy_kod_wazny(dni_do_wygasniecia):
    return dni_do_wygasniecia > 0





def filtruj_produkty(produkty, fraza):
    wynik = []

    for produkt in produkty:
        if fraza in produkt:
            wynik.append(produkt)

    return wynik









def czy_mozna_wyslac_zapytanie(liczba_zapytan):
    if liczba_zapytan < 100 and liczba_zapytan >= 0:
        return True
    return False




def pobierz_ostatnie_operacje(operacje, limit):
    return operacje[-limit:]





def pobierz_ustawienie(konfiguracja, klucz, domyslna):
    if klucz in konfiguracja:
        return konfiguracja[klucz]
    return domyslna







def czy_moze_edytowac(rola):
    if rola == "admin" or rola == "edytor":
        return True
    else:
        return False







def czy_serwer_dostepny(status, opoznienie):
    if status == "ONLINE" and opoznienie < 500:
        return True
    return False




def sprawdz_numer_telefonu(numer):
    if len(numer) != 9 or not numer.isdigit():
        raise ValueError("Nieprawidłowy numer")

    return True




def filtruj_zamowienia(zamowienia, status):
    wynik = []

    for zamowienie in zamowienia:
        if zamowienie["status"] == status:
            wynik.append(zamowienie)

    return wynik



def oblicz_sredni_czas(czasy):
    if len(czasy) == 0 or any (czas < 0 for czas in czasy):
        raise ValueError("Nieprawidłowe czasy")

    return sum(czasy) / len(czasy)





def sprawdz_uprawnienia(uzytkownik):
    return uzytkownik["aktywny"] and uzytkownik["rola"] in ["admin", "tester"]




def sprawdz_duplikaty(numery):
    return len(numery) == len(set(numery))



def czy_moze_sie_zalogowac(uzytkownik):
    return uzytkownik["aktywny"] and uzytkownik["haslo_poprawne"]



def oblicz_wartosc_magazynu(produkty):
    return sum(produkt["cena"] * produkt["ilosc"] for produkt in produkty)




def odczytaj_raport(sciezka):
    with open(sciezka, "r", encoding="utf-8") as plik:
        return plik.read()




# def czy_uzytkownik_ma_dostep(uzytkownik):
#     return uzytkownik["aktywny"] and uzytkownik["rola"] == "tester"





def czy_mozna_sprobowac(liczba_prob):
    return liczba_prob < 5




#
# def sprawdz_wiek(wiek):
#     if wiek < 18:
#         raise ValueError("Za młody użytkownik")
#
#     return True








def oblicz_cene(produkt, liczba_sztuk):
    if liczba_sztuk <= 0:
        raise ValueError("Nieprawidłowa liczba sztuk")

    return produkt["cena"] * liczba_sztuk





def czy_mozna_zarezerwowac(miejsca, liczba_osob):
    return miejsca >= liczba_osob and liczba_osob > 0



def czy_profil_kompletny(uzytkownik):
    return (
        uzytkownik["login"] != ""
        and uzytkownik["email"] != ""
        and uzytkownik["wiek"] >= 18
    )




def wyplac_pieniadze(saldo, kwota):
    if kwota <= 0:
        raise ValueError("Kwota musi być większa od zera")

    if kwota > saldo:
        raise ValueError("Brak wystarczających środków")

    return saldo - kwota




def zapisz_raport(sciezka, tresc):
    with open(sciezka, "w", encoding="utf-8") as plik:
        plik.write(tresc)





def oblicz_punkty(uzytkownik, punkty):
    if punkty < 0:
        raise ValueError("Punkty nie mogą być ujemne")

    return uzytkownik["punkty"] + punkty




def ustaw_priorytet(liczba_uzytkownikow, typ_bledu):
    if typ_bledu == "BEZPIECZENSTWO":
        return "KRYTYCZNY"

    if liczba_uzytkownikow >= 1000:
        return "WYSOKI"

    return "NORMALNY"



def wykryj_podejrzana_aktywnosc(operacje):
    if len(operacje) > 5:
        return True

    return False



def dodaj_blad(raport, blad):
    raport.append(blad)
    return raport



def czy_numer_zamowienia_poprawny(numer):
    return len(numer) == 8 and numer.isdigit()





def oblicz_dostawe(wartosc_zamowienia):
    if wartosc_zamowienia >= 200:
        return 0

    return 15



def czy_uzytkownik_ma_dostep(uzytkownik):
    return uzytkownik["aktywny"] and uzytkownik["rola"] == "admin"




def zastosuj_rabat(kod):
    if kod != "PROMO20":
        raise ValueError("Nieprawidłowy kod")

    return 20




def odczytaj_raport(sciezka):
    with open(sciezka, "r", encoding="utf-8") as plik:
        return plik.read()



def czy_moze_usunac_plik(pracownik):
    return pracownik["rola"] == "kierownik" and pracownik["aktywny"] == True



def czy_kod_produktu_poprawny(kod):
    return len(kod) == 6 and kod.isalnum()



def zmien_status_zgloszenia(status):
    dozwolone_statusy = ["NOWE", "W TRAKCIE", "ZAMKNIETE"]

    if status not in dozwolone_statusy:
        raise ValueError("Nieprawidlowy status")

    return status





def oblicz_wartosc_koszyka(produkty):
    suma = 0

    for produkt in produkty:
        suma += produkt["cena"] * produkt["ilosc"]

    return suma





def odczytaj_konfiguracje(sciezka):
    with open(sciezka, "r", encoding="utf-8") as plik:
        return plik.read()


def zaloguj_uzytkownika(login):
    print(f"Uzytkownik {login} zalogowany")




import os

def pobierz_srodowisko():
    return os.getenv("APP_ENV", "PRODUKCJA")




def pobierz_role():
    return os.getenv("USER_ROLE", "GOSC")



def pobierz_tryb():
    return os.getenv("APP_MODE", "NORMALNY")



def pobierz_baze():
    return os.getenv("DATABASE", "LOCAL")



import os

def pobierz_metode_platnosci():
    return os.getenv("PAYMENT_METHOD", "KARTA")


import os

def pobierz_adres_api():
    return os.getenv("API_URL", "http://localhost")



import os

def pobierz_poziom_dostepu():
    return os.getenv("ACCESS_LEVEL", "USER")


def zapisz_raport(sciezka, tresc):
    with open(sciezka, "w", encoding="utf-8") as plik:
        plik.write(tresc)




def odczytaj_raport(sciezka):
    with open(sciezka, "r", encoding="utf-8") as plik:
        return plik.read()




def odczytaj_konfiguracje(sciezka):
    with open(sciezka, "r", encoding="utf-8") as plik:
        return plik.read()



def zapisz_konfiguracje(sciezka, tresc):
    with open(sciezka, "w", encoding="utf-8") as plik:
        plik.write(tresc)

    return True




import os

def usun_plik(sciezka):
    if not os.path.exists(sciezka):
        raise FileNotFoundError("Plik nie istnieje")

    os.remove(sciezka)
    return True




import os

def pobierz_token():
    token = os.getenv("API_TOKEN")

    if token is None:
        raise ValueError("Brak tokenu API")

    return token




def sprawdz_dostep(uzytkownik):
    if not uzytkownik["aktywny"]:
        raise ValueError("Konto nieaktywne")

    return "Dostep przyznany"





def odczytaj_ustawienia(sciezka):
    with open(sciezka, "r", encoding="utf-8") as plik:
        tresc = plik.read()

    if not tresc:
        raise ValueError("Plik jest pusty")

    return tresc




def zapisz_log(sciezka, komunikat):
    if not komunikat:
        raise ValueError("Komunikat nie może być pusty")

    with open(sciezka, "a", encoding="utf-8") as plik:
        plik.write(komunikat + "\n")

    return True




def wyswietl_raport(liczba_testow, liczba_bledow):
    print(f"Wykonano testów: {liczba_testow}")
    print(f"Liczba błędów: {liczba_bledow}")





def zapisz_raport(sciezka, tresc):
    with open(sciezka, "w", encoding="utf-8") as plik:
        plik.write(tresc)

    print("Raport zapisany")
    return True



def zarejestruj_uzytkownika(login, haslo, email):
    if len(login) < 5 or len(login) > 15:
        raise ValueError("Nieprawidłowy login")

    if len(haslo) < 8 or len(haslo) > 20:
        raise ValueError("Nieprawidłowe hasło")

    if "@" not in email:
        raise ValueError("Nieprawidłowy email")

    return True




def wykonaj_platnosc(kwota, saldo, aktywne_konto):
    if kwota <= 0:
        raise ValueError("Nieprawidłowa kwota")

    if not aktywne_konto:
        raise PermissionError("Konto jest nieaktywne")

    if kwota > saldo:
        raise ValueError("Brak środków")

    return saldo - kwota





def zrealizuj_zamowienie(ilosc, cena, stan_magazynu):
    if ilosc <= 0:
        raise ValueError("Nieprawidłowa ilość")

    if cena <= 0:
        raise ValueError("Nieprawidłowa cena")

    if ilosc > stan_magazynu:
        raise ValueError("Brak produktów w magazynie")

    return ilosc * cena






def zaloguj(login, haslo, konto_aktywne, liczba_bledow):
    if not konto_aktywne:
        raise PermissionError("Konto nieaktywne")

    if liczba_bledow >= 3:
        raise PermissionError("Konto zablokowane")

    if login != "admin":
        raise ValueError("Nieprawidłowy login")

    if haslo != "Test12345":
        raise ValueError("Nieprawidłowe hasło")

    return "Zalogowano"





def sprawdz_uprawnienia(uzytkownik):
    if not uzytkownik["aktywny"]:
        raise PermissionError("Konto nieaktywne")

    if uzytkownik["rola"] != "admin":
        raise PermissionError("Brak uprawnień")

    return "Dostęp przyznany"





def zaloguj(uzytkownik, login, haslo):
    if not uzytkownik["aktywny"]:
        raise PermissionError("Konto nieaktywne")

    if uzytkownik["liczba_bledow"] >= 3:
        raise PermissionError("Konto zablokowane")

    if login != uzytkownik["login"]:
        raise ValueError("Nieprawidłowy login")

    if haslo != uzytkownik["haslo"]:
        raise ValueError("Nieprawidłowe hasło")

    return "Zalogowano pomyślnie"








def kup_produkt(uzytkownik, cena, stan_magazynu):
    if not uzytkownik["aktywny"]:
        raise PermissionError("Konto nieaktywne")

    if cena <= 0:
        raise ValueError("Nieprawidłowa cena")

    if stan_magazynu <= 0:
        raise ValueError("Produkt niedostępny")

    if uzytkownik["saldo"] < cena:
        raise ValueError("Brak środków")

    uzytkownik["saldo"] -= cena
    return uzytkownik["saldo"]
















def zapisz_raport(sciezka, tresc):
    if not tresc:
        raise ValueError("Raport jest pusty")

    sciezka.write_text(tresc, encoding="utf-8")
    return True



def odczytaj_raport(sciezka):
    if not sciezka.exists():
        raise FileNotFoundError("Raport nie istnieje")

    return sciezka.read_text(encoding="utf-8")











import os

def pobierz_srodowisko():
    return os.getenv("APP_ENV", "PRODUKCJA")


def wyswietl_status():
    print("System działa poprawnie")





def zarejestruj(uzytkownik, email, haslo):
    if uzytkownik["zablokowany"]:
        raise PermissionError("Użytkownik zablokowany")

    if len(email) < 5 or "@" not in email:
        raise ValueError("Nieprawidłowy email")

    if len(haslo) < 8:
        raise ValueError("Hasło jest za krótkie")

    if uzytkownik["email"] == email:
        raise ValueError("Email jest już zajęty")

    uzytkownik["email"] = email
    return "Rejestracja zakończona"



def zloz_zamowienie(uzytkownik, produkt, ilosc):
    if not uzytkownik["aktywny"]:
        raise PermissionError("Konto nieaktywne")

    if ilosc <= 0:
        raise ValueError("Nieprawidłowa ilość")

    if produkt["stan_magazynu"] < ilosc:
        raise ValueError("Brak produktów")

    koszt = produkt["cena"] * ilosc

    if uzytkownik["saldo"] < koszt:
        raise ValueError("Brak środków")

    uzytkownik["saldo"] -= koszt
    produkt["stan_magazynu"] -= ilosc

    return koszt

# Test nauki Git