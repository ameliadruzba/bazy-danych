from funcion import engine, conn, show_stations, add_station, delete_station

print('Hej, pomoge ci zarzadzac baza!')

while True:
    zapytanie = int(input('Wybierz co chcesz zrobic: 1.Wyswietlic Baze\n2.Dodaj stacje\n3.Usun stacje\n4.koniec'))
    if zapytanie == 1:
        show_stations()
    if zapytanie == 2:
        add_station()
    if zapytanie == 3: 
        delete_station()
    else:
        break
