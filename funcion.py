from sqlalchemy import create_engine, text, MetaData, Table, Column, String, Float

engine = create_engine('sqlite:///database.db')
conn = engine.connect()

meta = MetaData()

stations_table = Table(
    'stations',
    meta,
    Column('station', String, primary_key=True),
    Column('latitude', Float),
    Column('longitude', Float),
    Column('elevation', Float),
    Column('name', String),
    Column('country', String),
    Column('state', String)
)

def show_stations():
    zapytanie = int(input(f'1.Pokaz wszystkie stacje.\n2.Podaj konkretna ilosc stacji: '))
    if zapytanie == 1:
        stacje = conn.execute(text("SELECT * FROM stations")).fetchall()
        for r in stacje:
            print(r)

    elif zapytanie == 2:
        ilosc = int(input('Podaj ilosc stacji: '))
        stacje = conn.execute(text(f"SELECT * FROM stations LIMIT {ilosc}")).fetchall()
        for r in enumerate(stacje, start = 1):
            print(r)

def add_station():
    station = input("Podaj station (id): ")
    latitude = input("Podaj latitude: ")
    longitude = input("Podaj longitude: ")
    elevation = input("Podaj elevation: ")
    name = input("Podaj name: ")
    country = input("Podaj country: ")
    state = input("Podaj state: ")

    ins = stations_table.insert().values(
        station=station,
        latitude=latitude,
        longitude=longitude,
        elevation=elevation,
        name=name,
        country=country,
        state=state
    )
    conn.execute(ins)
    conn.commit()
    print('Dodano')

def delete_station():
    station_id = input("Podaj station do usuniecia: ")

    result = conn.execute(
        text("DELETE FROM stations WHERE station = :station"),
        {"station": station_id}
    )
    conn.commit()
    if result.rowcount > 0:
        print("Usunieto!")
    else:
        print("Nie znaleziono takiej stacji")