from program import czy_pelnoletni

def test_pelnoletni():
    assert czy_pelnoletni(25) == True
def test_niepelnoletni():
    assert czy_pelnoletni(15) == False


from program import sprawdz_logowanie

def test_sprawdz_logowanie():
    assert sprawdz_logowanie("tester", "abc123") == True
    assert sprawdz_logowanie("tester", "zle") == False
    assert sprawdz_logowanie("adam", "abc123") == False


from program import rabat

def test_rabat():
    assert rabat(200) == 10
    assert rabat(50) == 0
    assert rabat(100) == 10





from program import czy_jest_produkt

produkty = ["mysz", "klawiatura", "monitor"]

def test_czy_jest_produkt():
    assert czy_jest_produkt(produkty, "mysz") == True
    assert czy_jest_produkt(produkty, "drukarka") == False


from program import czy_poprawne_haslo

def test_czy_poprawne_haslo():
    assert czy_poprawne_haslo("python123") == True
    assert czy_poprawne_haslo("abc") == False


from program import czy_cena_poprawna

def test_czy_cena_poprawna():
    assert czy_cena_poprawna(100) == True
    assert czy_cena_poprawna(0) == False
    assert czy_cena_poprawna(1200) == False


from program import czy_aktywny

def test_czy_aktywny():
    assert czy_aktywny("tester", True) == True
    assert czy_aktywny("adam", True) == False
    assert czy_aktywny("tester", False) == False


from program import podziel

def test_podziel():
    assert podziel(10, 2) == 5
    assert podziel(9, 3) == 3


from program import czy_mozna_zarejestrowac

def test_czy_mozna_zarejestrowac():
    assert czy_mozna_zarejestrowac("maciej", 22) == True
    assert czy_mozna_zarejestrowac("", 22) == False
    assert czy_mozna_zarejestrowac("adam", 16) == False

from program import czy_haslo_poprawne

def test_czy_haslo_poprawne():
    assert czy_haslo_poprawne("python123") == True
    assert czy_haslo_poprawne("") == False


import pytest
from program import podziel

def test_podziel():
    with pytest.raises(ZeroDivisionError):
        podziel(10, 0)


import pytest
from program import sprawdz_wiek

def test_sprawdz_wiek():
    assert sprawdz_wiek(25) == True
    assert sprawdz_wiek(15) == False
    with pytest.raises(ValueError):
        sprawdz_wiek(-1)




from program import logowanie

def test_logowanie():
    assert logowanie("tester", "abc123") == "Sukces"
    assert logowanie("tester", "zle") == "Błędne dane"
    assert logowanie("adam", "abc123") == "Błędne dane"
    assert logowanie("", "abc123") == "Puste dane"

from program import czy_cena_poprawna

def test_czy_cena_poprawna():
    assert czy_cena_poprawna(1) == True
    assert czy_cena_poprawna(1000) == True
    assert czy_cena_poprawna(0) == False
    assert czy_cena_poprawna(1001) == False


from program import czy_cena_poprawna

def test_czy_cena_poprawna():
    assert czy_cena_poprawna(100) == True
    assert czy_cena_poprawna(0) == False
    assert czy_cena_poprawna(1000) == True
    assert czy_cena_poprawna(1500) == False


import pytest
from program import dodaj

@pytest.mark.parametrize("a, b, oczekiwany_wynik", [
    (2, 3, 5),
    (10, 5, 15),
    (-2, 2, 0)

])

def test_dodawania(a, b, oczekiwany_wynik):
    assert dodaj(a, b) == oczekiwany_wynik


import pytest
from program import czy_pelnoletni

@pytest.mark.parametrize("wiek, oczekiwany_wynik", [
    (20, True),
    (15, False),
    (18, True),
    (17, False)
])

def test_czy_pelnoletni(wiek, oczekiwany_wynik):
    assert czy_pelnoletni(wiek) == oczekiwany_wynik



import pytest
from program import sprawdz_logowanie

@pytest.mark.parametrize("login, haslo, oczekiwany_wynik", [
    ("tester", "abc123", True),
    ("tester", "zle", False),
    ("adam", "abc123", False),
    ("", "abc123", False)
])

def test_sprawdz_logowanie(login, haslo, oczekiwany_wynik):
    assert sprawdz_logowanie(login, haslo) == oczekiwany_wynik



import pytest
from program import czy_poprawny_wiek

@pytest.mark.parametrize("wiek, oczekiwany_wynik", [
    (17, False),
    (18, True),
    (19, True)
])

def test_czy_poprawny_wiek(wiek, oczekiwany_wynik):
    assert czy_poprawny_wiek(wiek) == oczekiwany_wynik


import pytest
from program import dodaj

@pytest.mark.parametrize("a, b, oczekiwany_wynik", [
    (2, 3, 5),
    (5, 5, 10),
    (10, 1, 11)
])

def test_dodawania(a, b, oczekiwany_wynik):
    assert dodaj(a, b) == oczekiwany_wynik









import pytest
from program import czy_pelnoletni

@pytest.mark.parametrize("wiek, oczekiwany_wynik",[
    (15, False),
    (17, False),
    (18, True),
    (30, True)
])

def test_czy_pelnoletni(wiek, oczekiwany_wynik):
    assert czy_pelnoletni(wiek) == oczekiwany_wynik


import pytest
from program import sprawdz_logowanie

@pytest.mark.parametrize("login, hasło, wynik", [
    ("tester", "abc123", True),
    ("tester", "zle", False),
    ("adam", "abc123", False),
    ("", "abc123", False)
])

def test_sprawdz_logowanie(login, hasło, wynik):
    assert sprawdz_logowanie(login, hasło) == wynik


import pytest
from program import czy_cena_poprawna

@pytest.mark.parametrize("cena, oczekiwany_wynik", [
    (1, True),
    (999, True),
    (1000, True),
    (0, False)
])

def test_czy_cena_poprawna(cena, oczekiwany_wynik):
    assert czy_cena_poprawna(cena) == oczekiwany_wynik


import pytest
from program import sprawdz_wiek

def test_sprawdz_wiek():
    assert sprawdz_wiek(20) == True
    assert sprawdz_wiek(15) == False

    with pytest.raises(ValueError):
        sprawdz_wiek(-1)


import pytest
from program import dodaj

@pytest.mark.parametrize("a, b, oczekiwany_wynik", [
    (1, 2, 3),
    (3, 4, 7),
    (5, 5, 10)
])


def test_dodawania(a, b, oczekiwany_wynik):
    assert dodaj(a, b) == oczekiwany_wynik


import pytest
from program import czy_pelnoletni

@pytest.mark.parametrize("wiek, oczekiwany_wynik", [
    (16, False),
    (18, True),
    (25, True)
])


def test_czy_pelnoletni(wiek, oczekiwany_wynik):
    assert czy_pelnoletni(wiek) == oczekiwany_wynik



import pytest
from program import sprawdz_logowanie

@pytest.mark.parametrize("login, haslo, oczekiwany_wynik", [

    ("tester", "abc123", True),
    ("tester", "zle", False),
    ("adam", "abc123", False),
])

def test_sprawdz_logowanie(login, haslo, oczekiwany_wynik):
    assert sprawdz_logowanie(login,haslo) == oczekiwany_wynik



import pytest
from program import dodaj

@pytest.mark.parametrize("a, b, oczekiwany_wynik", [
    (1, 2, 3),
    (3, 4, 7),
    (5, 5, 10)
])

def test_dodaj(a, b, oczekiwany_wynik):
    assert dodaj(a, b) == oczekiwany_wynik



import pytest
from program import znajdz_produkt

@pytest.mark.parametrize("nazwa, szukany_tekst, wynik", [
    ("Laptop Lenovo", "laptop", True),
    ("Mysz Logitech", "logitech", True),
    ("Klawiatura", "monitor", False),
    ("Telefon Samsung", "SAMSUNG", True),
    ("Monitor", "", True)
])

def test_znajdz_produkt(nazwa, szukany_tekst, wynik):
    assert znajdz_produkt(nazwa, szukany_tekst) == wynik



import pytest
from program import oblicz_sume

@pytest.mark.parametrize("ceny, oczekiwany_wynik", [
    ([20, 30, 50], 100),
    ([9.99, 10.01], 20),
    ([], 0),
    ([100], 100),
    ([0, 0, 0], 0)
])


def test_oblicz_sume(ceny, oczekiwany_wynik):
    assert oblicz_sume(ceny) == oczekiwany_wynik


import pytest
from program import czy_email_poprawny

@pytest.mark.parametrize("email, wynik", [
    ("adam@example.com", True),
    ("ola@firma.pl", True),
    ("adamexample.com", False),
    ("adam@firma", False),
    ("@firma.com", True),
    ("adam@@firma.com", False)

])

def test_czy_email_poprawny(email, wynik):
    assert czy_email_poprawny(email) == wynik


import pytest
from program import czy_status_poprawny

@pytest.mark.parametrize("status, wynik", [
    ("nowe", True),
    ("wysłane", True),
    ("dostarczone", True),
    ("anulowane", False),
    ("", False),
    ("NOWE", False)
])

def test_czy_status_poprawny(status, wynik):
    assert czy_status_poprawny(status) == wynik


import pytest
from program import czy_moze_probowac

@pytest.mark.parametrize("liczba_prob, oczekiwany_wynik",[
    (0, True),
    (1, True),
    (2, True),
    (3, False),
    (4, False),
    (-1, False)
])

def test_czy_moze_probowac(liczba_prob, oczekiwany_wynik):
    assert czy_moze_probowac(liczba_prob) == oczekiwany_wynik


import pytest
from program import policz_dostepne_produkty

@pytest.mark.parametrize("stany, wynik", [
    ([5, 0, 3, 0, 1], 3),
    ([0, 0, 0], 0),
    ([10], 1),
    ([], 0),
    ([-1, 2, 0, 4], 2)
])


def test_policz_dostepne_produkty(stany, wynik):
    assert policz_dostepne_produkty(stany) == wynik



import pytest
from program import utworz_status_raportu

@pytest.mark.parametrize("liczba_testow, liczba_bledow, wynik", [
    (10, 0, "OK"),
    (10, 1, "BŁĄD"),
    (100, 5, "BŁĄD"),
    (1, 0, "OK"),
    (0, 0, "BŁĄD")
])

def test_utworz_status_raportu(liczba_testow, liczba_bledow, wynik):
    assert utworz_status_raportu(liczba_testow, liczba_bledow) == wynik


import pytest
from program import czy_plik_jest_pdf

@pytest.mark.parametrize("nazwa_pliku, oczekiwany_wynik", [
    ("raport.pdf", True),
    ("dokument.PDF", True),
    ("zdjecie.png", False),
    ("raport.pdf.exe", False),
    ("plik", False)

])

def test_czy_plik_jest_pdf(nazwa_pliku, oczekiwany_wynik):
    assert czy_plik_jest_pdf(nazwa_pliku) == oczekiwany_wynik


import pytest
from program import policz_bledy

@pytest.mark.parametrize("logi, wynik", [
    (["ERROR: awaria", "INFO: start"], 1),
    (["INFO: start", "INFO: koniec"], 0),
    (["ERROR: A", "ERROR: B", "ERROR: C"], 3),
    ([], 0),
    (["NO ERROR", "ERROR: awaria"], 1)
])

def test_policz_bledy(logi, wynik):
    assert policz_bledy(logi) == wynik








import pytest
from program import czy_rezerwacja_poprawna

@pytest.mark.parametrize("liczba_miejsc, oczekiwany_wynik", [
    (1, True),
    (2, True),
    (4, True),
    (5, True),
    (0, False),
    (6, False)
])

def test_czy_rezerwacja_poprawna(liczba_miejsc, oczekiwany_wynik):
    assert czy_rezerwacja_poprawna(liczba_miejsc) == oczekiwany_wynik



import pytest
from program import utworz_raport

@pytest.mark.parametrize("wykonane, udane, oczekiwany_raport", [
    (10, 8, {"wykonane": 10, "udane": 8, "nieudane": 2}),
    (5, 5, {"wykonane": 5, "udane": 5, "nieudane": 0}),
    (4, 0, {"wykonane": 4, "udane": 0, "nieudane": 4}),
])
def test_utworz_raport(wykonane, udane, oczekiwany_raport):
    assert utworz_raport(wykonane, udane) == oczekiwany_raport


def test_utworz_raport_wiecej_udanych_niz_wykonanych():
    with pytest.raises(ValueError):
        utworz_raport(5, 7)



import pytest
from program import pobierz_nazwe

@pytest.mark.parametrize("dane, wynik", [
    ({"nazwa": "Raport"}, "Raport"),
    ({"nazwa": "Test"}, "Test"),
])

def test_pobierz_nazwe(dane, wynik):
    assert pobierz_nazwe(dane) == wynik

def test_pobierz_pusta_nazwa():
    with pytest.raises(ValueError):
        pobierz_nazwe({})



import pytest
from program import oblicz_skutecznosc

@pytest.mark.parametrize("Udane, Wszystkie, Wynik",[
    (8, 10, 80),
    (5, 5, 100),
    (0, 10, 0)
])

def test_oblicz_skutecznosc(Udane, Wszystkie, Wynik):
    assert oblicz_skutecznosc(Udane, Wszystkie) == Wynik

def test_oblicz_skutecznosc_zero():
    with pytest.raises(ValueError):
        oblicz_skutecznosc(5, 0)

def test_oblicz_skutecznosc_ujemna():
    with pytest.raises(ValueError):
        oblicz_skutecznosc(5, -1)



import pytest
from program import sprawdz_plik

@pytest.mark.parametrize("nazwa, wynik", [
    ("dane.csv", True),
    ("dane.CSV", True)
])

def test_sprawdz_plik(nazwa, wynik):
    assert sprawdz_plik(nazwa) == wynik

def test_sprawdz_plik_txt():
    with pytest.raises(ValueError):
        sprawdz_plik("dane.txt")



from program import czy_konto_zablokowane

def test_czy_konto_zablokowane():
    assert czy_konto_zablokowane(0) == False
    assert czy_konto_zablokowane(2) == False
    assert czy_konto_zablokowane(3) == True
    assert czy_konto_zablokowane(5) == True


import pytest
from program import oblicz_rabat


def test_oblicz_rabat():
    assert oblicz_rabat(100) == 0
    assert oblicz_rabat(199) == 0
    assert oblicz_rabat(200) == 20
    assert oblicz_rabat(300) == 30


import pytest
from program import czy_email_poprawny

@pytest.mark.parametrize("email, wynik", [
    ("adam@example.com", True),
    ("test.gmail.com", False),
    ("adam@examplecom", False),
    ("a@b.c", True),
])

def test_czy_email_poprawny(email, wynik):
    assert czy_email_poprawny(email) == wynik


import pytest
from program import czy_dostepny

@pytest.mark.parametrize("ilosc, wynik", [
    (10, True),
    (1, True),
    (0, False),
    (-1, False),
])

def test_czy_dostepny(ilosc, wynik):
    assert czy_dostepny(ilosc) == wynik













import pytest
from program import wykonaj_przelew

def test_wykonaj_przelew():
    assert wykonaj_przelew(100) == "Przelew wykonany"

def test_przelew_zero():
    with pytest.raises(ValueError):
        wykonaj_przelew(0)

def test_przelew_ujemna():
    with pytest.raises(ValueError):
        wykonaj_przelew(-50)





import pytest
from program import policz_bledy

@pytest.mark.parametrize("logi, wynik", [
    (["INFO: Start", "ERROR: Awaria"], 1),
    (["INFO: Start", "INFO: Koniec"], 0),
    (["ERROR: A", "ERROR: B", "INFO: C"], 2),
    ([], 0)
                        ])

def test_policz_bledy(logi, wynik):
    assert policz_bledy(logi) == wynik






import pytest
from program import oblicz_cene_koncowa

@pytest.mark.parametrize("cena, VIP, oczekiwany_wynik", [
    (100, True, 80),
    (100, False, 100),
    (50, True, 40),
    (0, False, 0)

])


def test_oblicz_cene_koncowa(cena, VIP, oczekiwany_wynik):
    assert oblicz_cene_koncowa(cena, VIP) == oczekiwany_wynik






import pytest
from program import sprawdz_haslo


def test_sprawdz_haslo():
    assert sprawdz_haslo("abcdefgh") == True
    assert sprawdz_haslo("test1234") == True

def test_za_krotkie_haslo():
    with pytest.raises(ValueError):
        sprawdz_haslo("abc")
    with pytest.raises(ValueError):
        sprawdz_haslo("1234567")







import pytest
from program import czy_mozna_zrealizowac_zamowienie


@pytest.mark.parametrize("stan_magazynu, płatność_opłacona, wynik", [
    (10, True, True),
    (0, True, False),
    (10, False, False),
    (0, False, False)
])


def test_czy_mozna_zrealizowac_zamowienie(stan_magazynu, płatność_opłacona, wynik):
    assert czy_mozna_zrealizowac_zamowienie(stan_magazynu, płatność_opłacona) == wynik








import pytest
from program import utworz_status


@pytest.mark.parametrize("liczba_testow, liczba_bledow, wynik", [
    (10, 0, "OK"),
    (10, 2, "BŁĄD"),
    (0, 0, "BRAK DANYCH")
])

def test_utworz_status(liczba_testow, liczba_bledow, wynik):
    assert utworz_status(liczba_testow, liczba_bledow) == wynik







import pytest

@pytest.mark.parametrize("wiek, wynik", [
    (16, False),
    (18, True),
    (25, True)
])
def test_czy_pelnoletni(wiek, wynik):
    assert czy_pelnoletni(wiek) == wynik









import pytest
from program import oblicz_rabat


@pytest.mark.parametrize("cena, wynik", [
    (199, 0),
    (200, 20),
    (300, 30)
])


def test_oblicz_rabat(cena, wynik):
    assert oblicz_rabat(cena) == wynik











import pytest
from program import oblicz_koszt_dostawy

@pytest.mark.parametrize("wartosc, ekspresowa, oczekiwany_koszt", [
    (100, False, 10),
    (100, True, 20),
    (200, False, 0),
    (250, True, 0)
])


def test_oblicz_koszt_dostawy(wartosc, ekspresowa, oczekiwany_koszt):
    assert oblicz_koszt_dostawy(wartosc, ekspresowa) == oczekiwany_koszt





# import pytest
# from program import oblicz_wartosc_koszyka
#
# @pytest.mark.parametrize("cena, liczba_sztuk, wynik", [
#     (10 ,3, 30),
#     (5, 0, 0),
#     (0, 4, 0)
# ])
#
# def test_oblicz_wartosc_koszyka(cena, liczba_sztuk, wynik):
#     assert oblicz_wartosc_koszyka(cena, liczba_sztuk) == wynik
#
#
# def test_ujemna_cena():
#     with pytest.raises(ValueError):
#         oblicz_wartosc_koszyka(-5, 2)
#
#
# def test_ujemna_liczba_sztuk():
#     with pytest.raises(ValueError):
#         oblicz_wartosc_koszyka(10, -2)









import pytest
from program import czy_odpowiedz_poprawna

@pytest.mark.parametrize("odpowiedz, wynik", [
    ({"status": 200, "dane": ["produkt1", "produkt2"]}, True),
    ({"status": 404, "dane": []}, False),
    ({"status": 200}, False)
])



def test_czy_odpowiedz_poprawna(odpowiedz, wynik):
    assert czy_odpowiedz_poprawna(odpowiedz) == wynik











import pytest
from program import czy_mozna_zarezerwowac


@pytest.mark.parametrize("wolne_miejsca, liczba_osob, oczekiwany_wynik", [
    (10, 3, True),
    (10, 10, True),
    (10, 11, False),
    (0, 1, False),
    (10, 0, False),
    (10, -1, False)
])


def test_czy_mozna_zarezerwowac(wolne_miejsca, liczba_osob, oczekiwany_wynik):
    assert czy_mozna_zarezerwowac(wolne_miejsca, liczba_osob) == oczekiwany_wynik









import pytest
from program import czy_kod_wazny


@pytest.mark.parametrize("dni_do_wygasniecia, oczekiwany_wynik", [
    (30, True),
    (1, True),
    (0, False),
    (-3, False)
])


def test_czy_kod_wazny(dni_do_wygasniecia, oczekiwany_wynik):
    assert czy_kod_wazny(dni_do_wygasniecia) == oczekiwany_wynik







# import pytest
# from program import filtruj_produkty
#
# produkty = ["Laptop Lenovo", "mysz Logitech", "LAPTOP ASUS"]
#
# @pytest.mark.parametrize("fraza, oczekiwany_wynik", [
#     ("laptop", ["Laptop Lenovo", "LAPTOP ASUS"]),
#     ("MYSZ", ["mysz Logitech"]),
#     ("telefon", [])
# ])
# def test_filtruj_produkty(fraza, oczekiwany_wynik):
#     assert filtruj_produkty(produkty, fraza) == oczekiwany_wynik













import pytest
from program import czy_mozna_wyslac_zapytanie


@pytest.mark.parametrize("liczba_zapytan, oczekiwany_wynik", [
    (0, True),
    (99, True),
    (100, False),
    (101, False),
    (-1, False),
])


def test_czy_mozna_wyslac_zapytanie(liczba_zapytan, oczekiwany_wynik):
    assert czy_mozna_wyslac_zapytanie(liczba_zapytan) == oczekiwany_wynik






# import pytest
# from program import pobierz_ostatnie_operacje
#
# @pytest.mark.parametrize("operacje, limit, oczekiwany_wynik", [
#     (["logowanie", "zakup", "wylogowanie"], 2, ["zakup", "wylogowanie"]),
#     (["logowanie", "zakup", "wylogowanie"], 5, ["logowanie", "zakup", "wylogowanie"]),
#     (["logowanie", "zakup", "wylogowanie"], 0, []),
# ])
#
#
# def test_pobierz_ostatnie_operacje(operacje, limit, oczekiwany_wynik):
#     assert pobierz_ostatnie_operacje(operacje, limit) == oczekiwany_wynik










import pytest
from program import pobierz_ustawienie

@pytest.mark.parametrize("konfiguracja, klucz, domyslna, oczekiwany_wynik", [
    ({"jezyk": "pl", "limit": 0}, "jezyk", "en", "pl"),
    ({"jezyk": "pl", "limit": 0}, "motyw", "jasny", "jasny"),
    ({"jezyk": "pl", "limit": 0}, "limit", 100, 0),
])

def test_pobierz_ustawienie(konfiguracja, klucz, domyslna, oczekiwany_wynik):
    assert pobierz_ustawienie(konfiguracja, klucz, domyslna) == oczekiwany_wynik









import pytest
from program import czy_moze_edytowac


@pytest.mark.parametrize("rola, oczekiwany_wynik", [
    ("admin", True),
    ("edytor", True),
    ("czytelnik", False),
    ("gosc", False),
    ("", False)

])

def test_czy_moze_edytowac(rola, oczekiwany_wynik):
    assert czy_moze_edytowac(rola) == oczekiwany_wynik






import pytest
from program import czy_serwer_dostepny

@pytest.mark.parametrize("status, opoznienie, oczekiwany_wynik", [
    ("ONLINE", 100, True),
    ("ONLINE", 499, True),
    ("ONLINE", 500, False),
    ("OFFLINE", 100, False),
    ("OFFLINE", 600, False)
])

def test_czy_serwer_dostepny(status, opoznienie, oczekiwany_wynik):
    assert czy_serwer_dostepny(status, opoznienie) == oczekiwany_wynik



import pytest
from program import sprawdz_numer_telefonu

def test_sprawdz_poprawny_numer_telefonu():
    assert sprawdz_numer_telefonu("123456789") == True


def test_sprawdz_zbyt_krotki_numer_telefonu():
    with pytest.raises(ValueError):
        sprawdz_numer_telefonu("12345678")


def test_sprawdz_zbyt_dlugi_numer_telefonu():
    with pytest.raises(ValueError):
        sprawdz_numer_telefonu("1234567890")


def test_sprawdz_numer_telefonu_z_literami():
    with pytest.raises(ValueError):
        sprawdz_numer_telefonu("12345abcd")


def test_sprawdz_numer_telefonu_ze_spacja():
    with pytest.raises(ValueError):
        sprawdz_numer_telefonu("123 56789")




import pytest
from program import filtruj_zamowienia



zamowienia = [
    {"id": 1, "status": "NOWE"},
    {"id": 2, "status": "WYSŁANE"},
    {"id": 3, "status": "NOWE"},
    {"id": 4, "status": "ANULOWANE"}
]


@pytest.mark.parametrize("zamowienia, status, oczekiwany_wynik", [
    (zamowienia, "NOWE", [
        {"id": 1, "status": "NOWE"},
        {"id": 3, "status": "NOWE"}
    ]),

    (zamowienia, "WYSŁANE", [
        {"id": 2, "status": "WYSŁANE"},
    ]),
    (zamowienia, "BRAK", []),
    ([], "NOWE", [])

])

def test_filtruj_zamowienia(zamowienia, status, oczekiwany_wynik):
    assert filtruj_zamowienia(zamowienia, status) == oczekiwany_wynik






import pytest
from program import oblicz_sredni_czas


@pytest.mark.parametrize("dane, oczekiwany_wynik", [
    ([2, 4, 6], 4),
    ([10, 10], 10),
    ([0, 5], 2.5)
])

def test_oblicz_sredni_czas(dane, oczekiwany_wynik):
    assert oblicz_sredni_czas(dane) == oczekiwany_wynik


def test_brak_danych():
    with pytest.raises(ValueError):
        oblicz_sredni_czas([])

def test_ujemna_liczba():
    with pytest.raises(ValueError):
        oblicz_sredni_czas([2, -1, 3])



# import pytest
# from program import sprawdz_uprawnienia
#
# @pytest.mark.parametrize("uzytkownik, oczekiwany_wynik", [
#     ({"aktywny": True, "rola": "admin"}, True),
#     ({"aktywny": True, "rola": "tester"}, True),
#     ({"aktywny": True, "rola": "gosc"}, False),
#     ({"aktywny": False, "rola": "admin"}, False),
#     ({"aktywny": False, "rola": "tester"}, False)
#
# ])
#
#
# def test_sprawdz_uprawnienia(uzytkownik, oczekiwany_wynik):
#     assert sprawdz_uprawnienia(uzytkownik) == oczekiwany_wynik







import pytest
from program import sprawdz_duplikaty


@pytest.mark.parametrize("numery, wynik", [
    ([1, 2, 3], True),
    ([1, 1, 2], False),
    ([5, 5, 5], False),
    ([], True),
    ([10], True)
])

def test_sprawdz_duplikaty(numery, wynik):
    assert sprawdz_duplikaty(numery) == wynik




# import pytest
# from program import czy_moze_sie_zalogowac
#
# @pytest.fixture
# def uzytkownik():
#     return {
#         "haslo_poprawne": True,
#         "aktywny": True
#     }
#
#
# def test_czy_uzytkownik_moze_sie_zalogowac(uzytkownik):
#     assert czy_moze_sie_zalogowac(uzytkownik) == True
#
#
# def test_czy_uzytkownik_z_blednym_haslem_moze_sie_zalogowac(uzytkownik):
#     uzytkownik["haslo_poprawne"] = False
#
#     assert czy_moze_sie_zalogowac(uzytkownik) == False










# import pytest
# from program import oblicz_wartosc_magazynu
#
#
#
# @pytest.fixture
# def produkty():
#     return [
#         {"nazwa": "Laptop", "cena": 3000, "ilosc": 2},
#         {"nazwa": "Mysz", "cena": 50, "ilosc": 5},
#         {"nazwa": "Monitor", "cena": 800, "ilosc": 1}]
#
#
#
# def test_sprawdz_wynik(produkty):
#     assert oblicz_wartosc_magazynu(produkty) == 7050
#
# def test_pusta_lista():
#     assert oblicz_wartosc_magazynu([]) == 0




import pytest
from program import odczytaj_raport


def test_odczytaj_raport(tmp_path):
    plik = tmp_path / "raport.txt"

    plik.write_text("WYNIK: OK", encoding="utf-8")

    assert odczytaj_raport(plik) == "WYNIK: OK"


def test_sprawdz_bledny_wynik(tmp_path):
    plik = tmp_path / "raport.txt"

    plik.write_text("WYNIK: BLAD", encoding="utf-8")

    assert odczytaj_raport(plik) == "WYNIK: BLAD"





@pytest.fixture
def konto_testowe():
    print("Tworzenie konta")

    yield {"saldo": 100}

    print("Usuwanie konta")


def test_czy_saldo_wynosi_100(konto_testowe):
    assert konto_testowe["saldo"] == 100


# import pytest
# from program import czy_uzytkownik_ma_dostep
#
#
# @pytest.fixture
# def uzytkownik():
#     return {
#         "login": "adam",
#          "rola": "tester",
#          "aktywny": True}
#
#
# def test_czy_uzytkownik_ma_dostep(uzytkownik):
#     assert czy_uzytkownik_ma_dostep(uzytkownik) == True




import pytest
from program import czy_mozna_sprobowac


@pytest.mark.parametrize("liczba_prob, wynik", [
    (0, True),
    (3, True),
    (4, True),
    (5, False),
    (6, False)

])


def test_czy_mozna_sprobowac(liczba_prob, wynik):
    assert czy_mozna_sprobowac(liczba_prob) == wynik



# import pytest
# from program import sprawdz_wiek
#
#
# def test_18_lat():
#     assert sprawdz_wiek(18) == True
#
# def test_25_lat():
#     assert sprawdz_wiek(25) == True
#
#
# def test_17_lat():
#     with pytest.raises(ValueError):
#         sprawdz_wiek(17)
#
# def test_10_lat():
#     with pytest.raises(ValueError):
#         sprawdz_wiek(10)



# import pytest
# from program import oblicz_cene
# @pytest.fixture
# def produkt():
#     return {
#         "nazwa": "Klawiatura",
#         "cena": 150
#     }
#
#
# @pytest.mark.parametrize("liczba_sztuk, wynik", [
#     (1, 150),
#     (2, 300),
#     (5, 750),
#     (10, 1500),
# ])
#
# def test_oblicz_cene(produkt, liczba_sztuk, wynik):
#     assert oblicz_cene(produkt, liczba_sztuk) == wynik


# def test_zero_sztuk(produkt):
#     with pytest.raises(ValueError):
#         oblicz_cene(produkt, 0)




import pytest
from program import czy_mozna_zarezerwowac


@pytest.mark.parametrize("dostepne_miejsca, liczba_osob, wynik", [
    (10, 2, True),
    (5, 5, True),
    (4, 5, False),
    (10, 0, False),
    (0, 1, False)
])

def test_czy_mozna_zarezerwowac(dostepne_miejsca, liczba_osob, wynik):
    assert czy_mozna_zarezerwowac(dostepne_miejsca, liczba_osob) == wynik



#
# import pytest
# from program import czy_profil_kompletny
#
#
# @pytest.fixture
# def uzytkownik():
#     return {
#         "login": "uzytkownik123",
#         "email": "uzytkownik@gmail.com",
#         "wiek": 19
#     }
#
#
# def test_czy_profil_jest_kompletny(uzytkownik):
#     assert czy_profil_kompletny(uzytkownik) == True
#
#
# def test_czy_profil_nie_jest_kompletny(uzytkownik):
#     uzytkownik["email"] = ""
#     assert czy_profil_kompletny(uzytkownik) == False




import pytest
from program import wyplac_pieniadze

@pytest.mark.parametrize("saldo, kwota, wynik", [
    (500, 100, 400),
    (500, 500, 0),
])

def test_wyplac_pieniadze(saldo, kwota, wynik):
    assert wyplac_pieniadze(saldo, kwota) == wynik

def test_kwota_zero():
    with pytest.raises(ValueError):
        wyplac_pieniadze(500, 0)

def test_kwota_ujemna():
    with pytest.raises(ValueError):
        wyplac_pieniadze(500, -10)

def test_kwota_wieksza_niz_saldo():
    with pytest.raises(ValueError):
        wyplac_pieniadze(500, 600)









#
# def test_zapisz_raport(tmp_path):
#     sciezka = tmp_path / "raport.txt"
#     tresc = "TESTY: 10, BLEDY: 0"
#
#     zapisz_raport(sciezka, tresc)
#
#     assert sciezka.read_text(encoding="utf-8") == tresc
#
#
#
# def test_zapisz_raport_drugi(tmp_path):
#     sciezka = tmp_path / "raport.txt"
#     tresc = "TESTY: 5, BLEDY: 2"
#
#     zapisz_raport(sciezka, tresc)
#
#     assert sciezka.read_text(encoding="utf-8") == tresc
#
#
#
#


# import pytest
# from program import oblicz_punkty
#
#
# @pytest.fixture
# def uzytkownik():
#     return {
#         "punkty": 100
#     }
#
# @pytest.mark.parametrize("dodawane_punkty, wynik", [
#     (10, 110),
#     (0, 100),
#     (50, 150),
# ])
#
# def test_oblicz_punkty(uzytkownik, dodawane_punkty, wynik):
#     assert oblicz_punkty(uzytkownik, dodawane_punkty) == wynik



# def test_ujemna_liczba_punktow(uzytkownik):
#     with pytest.raises(ValueError):
#         oblicz_punkty(uzytkownik, -5)




import pytest
from program import ustaw_priorytet


@pytest.mark.parametrize("uzytkownicy, typ_bledu, wynik", [
    (10, "BEZPIECZENSTWO", "KRYTYCZNY"),
    (1500, "WYDAJNOSC", "WYSOKI"),
    (999, "WYDAJNOSC", "NORMALNY"),
    (1000, "WYDAJNOSC", "WYSOKI"),
    (5, "INTERFEJS", "NORMALNY")
                         ])

def test_ustaw_priorytet(uzytkownicy, typ_bledu, wynik):
    assert ustaw_priorytet(uzytkownicy, typ_bledu) == wynik




import pytest
from program import wykryj_podejrzana_aktywnosc

@pytest.mark.parametrize("operacje, wynik", [
    ([], False),
    ([1, 2, 3], False),
    ([1, 2, 3, 4, 5], False),
    ([1, 2, 3, 4, 5, 6], True),
    ([1, 2, 3, 4, 5, 6, 7], True)
])


def test_wykryj_podejrzana_aktywnosc(operacje, wynik):
    assert wykryj_podejrzana_aktywnosc(operacje) == wynik




# import pytest
# from program import dodaj_blad
#
#
# @pytest.fixture
# def raport():
#     return ["BLAD_LOGOWANIA", "BLAD_API"]
#
#
# def test_dodaj_blad_dodaje_element(raport):
#     assert dodaj_blad(raport, "BLAD_BAZY") == raport
#
#
# def test_dodaj_blad_zachowuje_stare_bledy(raport):
#     assert "BLAD_LOGOWANIA" in raport
#     assert "BLAD_API" in raport
#
#
# zmienna =  ["BLAD_LOGOWANIA", "BLAD_API", "BLAD_BAZY"]
# def test_dodaj_blad_zwraca_zaktualizowany_raport(raport):
#     assert dodaj_blad("BLAD_BAZY") in raport



import pytest
from program import czy_numer_zamowienia_poprawny


def test_poprawny_numer():
    assert czy_numer_zamowienia_poprawny("12345678")


def test_bledny_numer1():
    assert czy_numer_zamowienia_poprawny("1234567") == False

def test_bledny_numer2():
    assert czy_numer_zamowienia_poprawny("123456789") == False

def test_bledny_numer3():
    assert czy_numer_zamowienia_poprawny("1234AB78") == False



import pytest
from program import oblicz_dostawe


@pytest.mark.parametrize("wartosc_zamowienia, oczekiwany_koszt_dostawy", [
    (50, 15),
    (100, 15),
    (199, 15),
    (200, 0),
    (300, 0)
])



def test_oblicz_dostawe(wartosc_zamowienia, oczekiwany_koszt_dostawy):
    assert oblicz_dostawe(wartosc_zamowienia) == oczekiwany_koszt_dostawy



# import pytest
# from program import czy_uzytkownik_ma_dostep
#
#
# @pytest.fixture
# def uzytkownik():
#     return {
#     "login": "adam",
#     "aktywny": True,
#     "rola": "admin"
# }
#
#
# def test_aktywny_admin(uzytkownik):
#     assert czy_uzytkownik_ma_dostep(uzytkownik) == True
#
#
# def test_nieaktywny_admin(uzytkownik):
#     uzytkownik["aktywny"] = False
#     assert czy_uzytkownik_ma_dostep(uzytkownik) == False
#
#
# def test_aktywny_zwykly_uzytkownik(uzytkownik):
#     uzytkownik["rola"] = "zwykly_uzytkownik"
#     assert czy_uzytkownik_ma_dostep(uzytkownik) == False



import pytest
from program import zastosuj_rabat


def test_poprawny_kod():
    assert zastosuj_rabat("PROMO20") == 20

def test_bledny_kod1():
    with pytest.raises(ValueError):
        zastosuj_rabat("PROMO10")

def test_bledny_kod2():
    with pytest.raises(ValueError):
        zastosuj_rabat("ABC")


def test_bledny_kod3():
    with pytest.raises(ValueError):
        zastosuj_rabat("")



import pytest
from program import odczytaj_raport


def test_odczytaj_raport(tmp_path):
    sciezka = tmp_path / "raport.txt"
    sciezka.write_text("TEST ZAKONCZONY", encoding="utf-8")


    assert odczytaj_raport(sciezka) == "TEST ZAKONCZONY"




@pytest.fixture
def baza_danych():
    print("Przygotowanie bazy")
    yield ["uzytkownik1", "uzytkownik2"]
    print("Sprzatanie bazy")



def test_baza_danych(baza_danych):
    assert len(baza_danych) == 2
    assert "uzytkownik1" in baza_danych



import pytest
from program import czy_moze_usunac_plik


@pytest.fixture
def pracownik():
    return {
    "rola": "kierownik",
    "aktywny": True
    }


def test_aktywny_kierownik(pracownik):
    assert czy_moze_usunac_plik(pracownik) == True

def test_nieaktywny_kierownik(pracownik):
    pracownik["aktywny"] = False
    assert czy_moze_usunac_plik(pracownik) == False

def test_aktywny_pracownik(pracownik):
    pracownik["rola"] = "pracownik"
    assert czy_moze_usunac_plik(pracownik) == False

def test_aktywny_administrator(pracownik):
    pracownik["rola"] = "administrator"
    assert czy_moze_usunac_plik(pracownik) == False


import pytest
from program import czy_kod_produktu_poprawny


@pytest.mark.parametrize("kod, oczekiwany_wynik", [
    ("ABC123", True),
    ("123456", True),
    ("ABC12", False),
    ("ABCDEFG", False),
    ("ABC 12", False),
    ("ABC!23", False),
])


def test_czy_kod_produktu_poprawny(kod, oczekiwany_wynik):
    assert czy_kod_produktu_poprawny(kod) == oczekiwany_wynik


import pytest
from program import zmien_status_zgloszenia


@pytest.mark.parametrize("wartosc, oczekiwany_wynik", [
    ("NOWE", "NOWE"),
    ("W TRAKCIE","W TRAKCIE"),
    ("ZAMKNIETE", "ZAMKNIETE")
])


def test_prawidlowy_status(wartosc, oczekiwany_wynik):
    assert zmien_status_zgloszenia(wartosc) == oczekiwany_wynik

def test_nieprawidlowy_status1():
    with pytest.raises(ValueError):
        zmien_status_zgloszenia("USUNIETE")


def test_nieprawidlowy_status2():
    with pytest.raises(ValueError):
        zmien_status_zgloszenia("")



import pytest
from program import oblicz_wartosc_koszyka


@pytest.fixture
def koszyk():
    return [
    {"nazwa": "Produkt A", "cena": 10, "ilosc": 2},
    {"nazwa": "Produkt B", "cena": 20, "ilosc": 1}
]


def test_laczna_wartosc_koszyka(koszyk):
    assert oblicz_wartosc_koszyka(koszyk) == 40


def test_koszyk_zawierajacy_jeden_produkt(koszyk):
    assert oblicz_wartosc_koszyka([koszyk[0]]) == 20



import pytest
from program import odczytaj_konfiguracje


def test_przyklad(tmp_path):
    sciezka = tmp_path / "konfiguracja.txt"
    sciezka.write_text("TRYB_TESTOWY", encoding="utf-8")
    wynik = odczytaj_konfiguracje(sciezka)

    assert wynik == "TRYB_TESTOWY"





import pytest

@pytest.fixture
def sesje():
    print("Tworzenie sesji")
    yield ["sesja_1", "sesja_2"]
    print("Usuwanie sesji")



def test_sesje(sesje):
    assert len(sesje) == 2
    assert "sesja_1" in sesje


import pytest
from program import zaloguj_uzytkownika


def test_zaloguj_uzytkownika(capsys):
    zaloguj_uzytkownika("adam")
    wynik = capsys.readouterr()

    assert wynik.out == "Uzytkownik adam zalogowany\n"



import pytest
from program import pobierz_srodowisko

def test_srodowisko_test(monkeypatch):
    monkeypatch.setenv("APP_ENV", "TEST")
    assert pobierz_srodowisko() == "TEST"

def test_srodowisko_domyslne(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)

    assert pobierz_srodowisko() == "PRODUKCJA"



import pytest
from program import pobierz_role


def test_rola(monkeypatch):
    monkeypatch.setenv("USER_ROLE", "ADMIN")

    assert pobierz_role() == "ADMIN"


import pytest
from program import pobierz_tryb

def test_tryb(monkeypatch):
    monkeypatch.setenv("APP_MODE", "AWARYJNY")

    assert pobierz_tryb() == "AWARYJNY"


import pytest
from program import pobierz_baze

def test_bazy(monkeypatch):
    monkeypatch.delenv("DATABASE", raising=False)

    assert pobierz_baze() == "LOCAL"


import pytest
from program import pobierz_metode_platnosci

def test_metode_platnosci_blik(monkeypatch):
    monkeypatch.setenv("PAYMENT_METHOD", "BLIK")

    assert pobierz_metode_platnosci() == "BLIK"


def test_metode_platnosci_karta(monkeypatch):
    monkeypatch.delenv("PAYMENT_METHOD", raising=False)

    assert pobierz_metode_platnosci() == "KARTA"


import pytest
from program import pobierz_adres_api

def test_adres_testpl(monkeypatch):
    monkeypatch.setenv("API_URL", "https://test.pl")

    assert pobierz_adres_api() == "https://test.pl"

def test_adres_nie_istnieje(monkeypatch):
    monkeypatch.delenv("API_URL", raising=False)

    assert pobierz_adres_api() == "http://localhost"



import pytest
from program import pobierz_poziom_dostepu


def test_pobierz_poziom_dostepu(monkeypatch):
    monkeypatch.setenv("ACCESS_LEVEL", "USER")



@pytest.mark.parametrize("poziom, oczekiwany_wynik", [
    ("ADMIN", "ADMIN"),
    ("MODERATOR", "MODERATOR"),
    ("USER", "USER"),
])

def test_pobierz_poziom_dostepu(monkeypatch, poziom, oczekiwany_wynik):
    monkeypatch.setenv("ACCESS_LEVEL", poziom)

    assert pobierz_poziom_dostepu() == oczekiwany_wynik



import pytest
from program import zapisz_raport



def test_zapisz_raport(tmp_path):
    sciezka = tmp_path / "raport.txt"

    zapisz_raport(sciezka, "TESTY ZAKONCZONE")

    assert sciezka.exists()

    with open(sciezka, "r", encoding="utf-8") as plik:
        wynik = plik.read()
    assert wynik == "TESTY ZAKONCZONE"




import pytest
from program import odczytaj_raport



def test_odczytaj_raport(tmp_path):
    sciezka = tmp_path / "wyniki.txt"
    sciezka.write_text("5 TESTOW UKONCZONYCH", encoding="utf-8")
    wynik = odczytaj_raport(sciezka)

    assert wynik == "5 TESTOW UKONCZONYCH"



import pytest
from program import odczytaj_konfiguracje



def test_odczytaj_konfiguracje(tmp_path):
    sciezka = tmp_path / "konfiguracje.txt"

    with pytest.raises(FileNotFoundError):

        odczytaj_konfiguracje(sciezka)


import pytest
from program import zapisz_konfiguracje


def test_zapisz_konfiguracje(tmp_path):
    sciezka = tmp_path / "config.txt"
    wynik = zapisz_konfiguracje(sciezka, "TRYB_TESTOWY")


    zawartosc = sciezka.read_text(encoding="utf-8")
    assert zawartosc == "TRYB_TESTOWY"
    assert wynik == True


import pytest
from program import usun_plik

def test_usun_plik(tmp_path):
    sciezka = tmp_path / "plik.txt"
    sciezka.write_text("TEST", encoding="utf-8")
    wynik = usun_plik(sciezka)
    assert wynik == True
    assert not sciezka.exists()

def test_usun_nieistniejacy_plik(tmp_path):
    sciezka = tmp_path / "brak.txt"
    with pytest.raises(FileNotFoundError):
        usun_plik(sciezka)




import pytest
from program import pobierz_token




def test_abc123(monkeypatch):
    monkeypatch.setenv("API_TOKEN", "ABC123")

    assert pobierz_token() == "ABC123"



def test_error(monkeypatch):
    monkeypatch.delenv("API_TOKEN", raising=False)
    with pytest.raises(ValueError):
        pobierz_token()



# import pytest
# from program import sprawdz_dostep
#
#
#
# @pytest.fixture
# def uzytkownik():
#     dane = {"login": "adam", "aktywny": True}
#     yield dane
#
#
# def test_aktywny_uzytkownik(uzytkownik):
#     assert sprawdz_dostep(uzytkownik) == "Dostep przyznany"
#
#
# def test_nieaktywny_uzytkownik(uzytkownik):
#     uzytkownik["aktywny"] = False
#     with pytest.raises(ValueError):
#         sprawdz_dostep(uzytkownik)



import pytest
from program import odczytaj_ustawienia


def test_plik_zawiera_dane(tmp_path):
    sciezka = tmp_path / "ustawienia.txt"
    sciezka.write_text("TRYB_PRODUKCYJNY", encoding="utf-8")
    wynik = odczytaj_ustawienia(sciezka)
    assert wynik == "TRYB_PRODUKCYJNY"



def test_plik_jest_pusty(tmp_path):
    sciezka = tmp_path / "pusty.txt"
    sciezka.write_text("", encoding="utf-8")
    with pytest.raises(ValueError):
        odczytaj_ustawienia(sciezka)




import pytest
from program import zapisz_log


def test_poprawny_zapis(tmp_path):
    sciezka = tmp_path / "log.txt"
    wynik = zapisz_log(sciezka, "BLAD LOGOWANIA")
    zawartosc = sciezka.read_text(encoding="utf-8")
    assert wynik == True
    assert "BLAD LOGOWANIA" in zawartosc

def test_error(tmp_path):
    sciezka = tmp_path / "log.txt"
    with pytest.raises(ValueError):
        zapisz_log(sciezka, "")


def test_zachowanie_wczesniejszych_logow(tmp_path):
    sciezka = tmp_path / "log.txt"
    zapisz_log(sciezka, "BLAD 1")
    zapisz_log(sciezka, "BLAD 2")
    zawartosc = sciezka.read_text(encoding="utf-8")
    assert (zawartosc == "BLAD 1\n"
                         "BLAD 2\n")



import pytest
from program import wyswietl_raport

def test_wyswietl_raport(capsys):
    wyswietl_raport(10, 2)
    wynik = capsys.readouterr()

    assert "Wykonano testów: 10" in wynik.out
    assert "Liczba błędów: 2" in wynik.out





# import pytest
# from program import zapisz_raport
#
#
# def test_zapisz_raport(tmp_path):
#     sciezka = tmp_path / "raport.txt"
#     wynik = zapisz_raport(sciezka, "TESTY ZAKONCZONE")
#     zawartosc = sciezka.read_text(encoding="utf-8")
#     assert wynik == True
#     assert "TESTY ZAKONCZONE" in zawartosc
#
# def test_czy_raport_zapisany(tmp_path, capsys):
#     sciezka = tmp_path / "raport.txt"
#     zapisz_raport(sciezka, "TESTY ZAKONCZONE")
#     wynik = capsys.readouterr()
#     assert "Raport zapisany" in wynik.out



import pytest
from program import zarejestruj_uzytkownika

def test_zarejestruj_uzytkownika_z_poprawnymi_danymi():
    assert zarejestruj_uzytkownika("abc1234", "haslo123456", "uzytkownik@gmail.com") == True

def test_za_krotki_login():
    with pytest.raises(ValueError):
        zarejestruj_uzytkownika("abc1", "haslo123456", "uzytkownik@gmail.com")


def test_za_krotkie_haslo():
    with pytest.raises(ValueError):
        zarejestruj_uzytkownika("abc1234", "has1", "uzytkownik@gmail.com")



def test_nieprawidlowy_email():
    with pytest.raises(ValueError):
        zarejestruj_uzytkownika("abc1234", "has123456", "uzytkownikgmail.com")


@pytest.mark.parametrize("login, haslo, email", [
    ("abc1", "haslo123", "adam@gmail.com"),
    ("abc1111111111111", "haslo123", "adam@gmail.com"),
])

def test_zarejestruj_uzytkownika(login, haslo, email):
    with pytest.raises(ValueError):
        zarejestruj_uzytkownika(login, haslo, email)




# import pytest
# from program import wykonaj_platnosc
#
#
# def test_poprawna_platnosc():
#     assert wykonaj_platnosc(100, 500, True) == 400
#
# def test_platnosc_rowna_saldu():
#     assert wykonaj_platnosc(100, 100, True) == 0
#
# def test_platnosc_wieksza_niz_saldo():
#     with pytest.raises(ValueError):
#         wykonaj_platnosc(200, 100, True)
#
#
# def test_kwota_rowna_zero():
#     with pytest.raises(ValueError):
#         wykonaj_platnosc(0, 100, True)
#
#
# def test_niekatywne_konto():
#     with pytest.raises(PermissionError):
#         wykonaj_platnosc(10, 100, False)
#
#
# @pytest.mark.parametrize("kwota, saldo, aktywne_konto", [
#     (10, 9, True),
#     (10, 0, True),
#     (0, 100, True)
# ])
#
#
# def test_wykonj_platnosc(kwota, saldo, aktywne_konto):
#     with pytest.raises(ValueError):
#         wykonaj_platnosc(kwota, saldo, aktywne_konto)




import pytest
from program import zrealizuj_zamowienie


def test_dwa_produkty():
    assert zrealizuj_zamowienie(2, 50, 200) == 100


def test_zamowienie_wszystkiego():
    assert zrealizuj_zamowienie(200, 10, 200) == 2000


def test_zbyt_duzo_produktow():
    with pytest.raises(ValueError):
        zrealizuj_zamowienie(201, 200, 200)

def test_zero_produktow():
    with pytest.raises(ValueError):
        zrealizuj_zamowienie(0, 50, 200)

def test_cena_0():
    with pytest.raises(ValueError):
        zrealizuj_zamowienie(2, 0, 200)


@pytest.mark.parametrize("ilosc, cena, stan_magazynu", [
    (0, 10, 100),
    (5, 100, 2),
    (-1, 10, 100)
])

def test_zrealizuj_zamowienie(ilosc, cena, stan_magazynu):
    with pytest.raises(ValueError):
        zrealizuj_zamowienie(ilosc, cena, stan_magazynu)



def test_magazyn_ma_0_produktow():
    with pytest.raises(ValueError):
        zrealizuj_zamowienie(10, 10, 0)





# import pytest
# from program import zaloguj
#
# def test_poprawne_dane():
#     assert zaloguj("admin", "Test12345", True, 1)
#
# def test_nieprawidlowy_login():
#     with pytest.raises(ValueError):
#         zaloguj("adam", "Tester1234", True, 1)
#
# def test_nieprawidlowe_haslo():
#     with pytest.raises(ValueError):
#         zaloguj("admin", "Tester123", True, 1)
#
# def test_niekatywne_konto():
#     with pytest.raises(PermissionError):
#         zaloguj("admin", "Test12345", False, 1)
#
#
# def test_trzy_bledy():
#     with pytest.raises(PermissionError):
#         zaloguj("admin", "Test12345", True, 3)
#
#
# @pytest.mark.parametrize("login, haslo, konto_aktywne, liczba_bledow", [
#     ("admin", "Test1234", True, 2),
#     ("admin", "Test1", True, 1),
#     ("admin", "Tes", True, 1),
# ])
#
# def test_zaloguj(login, haslo, konto_aktywne, liczba_bledow):
#     with pytest.raises(ValueError):
#         zaloguj(login, haslo, konto_aktywne, liczba_bledow)
#
#
# def test_dwa_bledy():
#     assert zaloguj("admin", "Test12345", True, 2) == "Zalogowano"


# import pytest
# from program import sprawdz_uprawnienia
#
#
# @pytest.fixture
# def uzytkownik():
#     dane = {"rola": "admin", "aktywny": True}
#     yield dane
#
#
# def test_aktywny_admin(uzytkownik):
#     assert sprawdz_uprawnienia(uzytkownik) == "Dostęp przyznany"
#
# def test_niekatywny_admin(uzytkownik):
#     uzytkownik["aktywny"] = False
#     with pytest.raises(PermissionError):
#         sprawdz_uprawnienia(uzytkownik)
#
#
# def test_aktywny_zwykly_uzytkownik(uzytkownik):
#     uzytkownik["rola"] = ("zwykly_uzytkownik")
#     with pytest.raises(PermissionError):
#         sprawdz_uprawnienia(uzytkownik)


#
# import pytest
# from program import zaloguj
#
#
# @pytest.fixture
# def uzytkownik():
#     dane = {"aktywny": True, "liczba_bledow": 0,  "login": "login123", "haslo": "haslo123"}
#     yield dane
#
#
# def test_udane_logowanie(uzytkownik):
#     assert zaloguj(uzytkownik, uzytkownik["login"], uzytkownik["haslo"]) == "Zalogowano pomyślnie"
#
#
# def test_nieprawidlowy_login(uzytkownik):
#     with pytest.raises(ValueError):
#         zaloguj(uzytkownik, "abc", "haslo123")
#
# def test_nieprawidlowe_haslo(uzytkownik):
#     with pytest.raises(ValueError):
#         zaloguj(uzytkownik, "login123", "abc")
#
# def test_niekatywne_konto(uzytkownik):
#     uzytkownik["aktywny"] = False
#     with pytest.raises(PermissionError):
#         zaloguj(uzytkownik, "login123", "haslo123")
#
#
# def test_trzy_bledne_proby(uzytkownik):
#     uzytkownik["liczba_bledow"] = 3
#     with pytest.raises(PermissionError):
#         zaloguj(uzytkownik, "login123", "haslo123")
#
#
#
# @pytest.mark.parametrize("haslo", [
#     "aaa",
#     "adam",
#     "login",
# ])
#
# def test_nieprawidlowe_hasla(uzytkownik,  haslo):
#     with pytest.raises(ValueError):
#         zaloguj(uzytkownik, "login123", haslo)

#
#
# import pytest
# from program import kup_produkt
#
#
# @pytest.fixture
# def uzytkownik():
#     dane = {"aktywny": True, "saldo": 500}
#     yield dane
#
#
# def test_saldo_400(uzytkownik):
#     assert kup_produkt(uzytkownik, 100, 10) == 400
#
# def test_saldo_0(uzytkownik):
#     uzytkownik["saldo"] = 100
#     assert kup_produkt(uzytkownik, 100, 10) == 0
#
# def test_za_male_saldo(uzytkownik):
#     uzytkownik["saldo"] = 50
#     with pytest.raises(ValueError):
#         kup_produkt(uzytkownik, 100, 10)
#
#
# def test_darmowy_produkt(uzytkownik):
#     with pytest.raises(ValueError):
#         kup_produkt(uzytkownik, 0, 10)
#
# def test_brak_produktow(uzytkownik):
#     with pytest.raises(ValueError):
#         kup_produkt(uzytkownik, 10, 0)
#
#
# def test_niekatywny_uzytkownik(uzytkownik):
#     uzytkownik["aktywny"] = False
#     with pytest.raises(PermissionError):
#         kup_produkt(uzytkownik, 10, 10)
#
#
# @pytest.mark.parametrize("cena, stan_magazynu", [
#     (-1, 10),
#     (0, 20),
#     (-2, 10),
#     (-3, 30)
# ])
#
# def test_kup_produkt(uzytkownik, cena, stan_magazynu):
#     with pytest.raises(ValueError):
#         kup_produkt(uzytkownik, cena, stan_magazynu)











import pytest
from program import zapisz_raport, odczytaj_raport




def test_zapisz_raport(tmp_path):
    sciezka = tmp_path / "raport.txt"
    wynik = zapisz_raport(sciezka, "Test zakończony")
    zawartosc = sciezka.read_text(encoding="utf-8")
    assert wynik == True
    assert "Test zakończony" in zawartosc


def test_pusty_raport(tmp_path):
    sciezka = tmp_path / "raport.txt"
    with pytest.raises(ValueError):
        zapisz_raport(sciezka, "")


def test_nieistniejacy_plik(tmp_path):
    sciezka = tmp_path / "raport.txt"
    with pytest.raises(FileNotFoundError):
        odczytaj_raport(sciezka)







import pytest
from program import pobierz_srodowisko, wyswietl_status



def test_pobierz_srodowisko(monkeypatch):
    monkeypatch.setenv("APP_ENV", "TEST")

    assert pobierz_srodowisko() == "TEST"



def test_brak_zmiennej(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)
    assert pobierz_srodowisko() == "PRODUKCJA"



def test_wyswietl_status(capsys):
    wyswietl_status()
    wynik = capsys.readouterr()

    assert "System działa poprawnie" in wynik.out










import pytest
from program import zloz_zamowienie


@pytest.fixture
def uzytkownik():
    return {
        "aktywny": True,
        "saldo": 500
    }

@pytest.fixture
def produkt():
    return {
        "cena": 50,
        "stan_magazynu": 100
    }

def test_poprawne_zamowienie(uzytkownik, produkt):
    assert zloz_zamowienie(uzytkownik, produkt, 2) == 100
    assert uzytkownik["saldo"] == 400
    assert produkt["stan_magazynu"] == 98


def test_nieaktywne_konto(uzytkownik, produkt):
    uzytkownik["aktywny"] = False
    with pytest.raises(PermissionError):
        zloz_zamowienie(uzytkownik, produkt, 2)


def test_nieprawidlowa_ilosc(uzytkownik, produkt):
    with pytest.raises(ValueError):
        zloz_zamowienie(uzytkownik, produkt, 0)


def test_brak_produktow(uzytkownik, produkt):
    with pytest.raises(ValueError):
        zloz_zamowienie(uzytkownik, produkt, 101)


def test_brak_srodkow(uzytkownik, produkt):
    uzytkownik["saldo"] = 40
    with pytest.raises(ValueError):
        zloz_zamowienie(uzytkownik, produkt, 1)



@pytest.mark.parametrize("ilosc", [
    (-1),
    (0),
    (-2)
])


def test_zloz_zamowienie(uzytkownik, produkt, ilosc):
    with pytest.raises(ValueError):
        zloz_zamowienie(uzytkownik, produkt, ilosc)