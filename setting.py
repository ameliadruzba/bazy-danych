import sqlalchemy
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
import pandas as pd

engine = create_engine('sqlite:///database.db') # laczymy sie z baza sqlite


stations = pd.read_csv('clean_stations.csv') 
measure = pd.read_csv('clean_measure.csv')

stations.to_sql('stations', engine, index=False, if_exists="replace")
measure.to_sql('measure', engine, index=False, if_exists="replace")

print('Baza zostala utworzona')