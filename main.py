# import datetime
import os
import pandas as pd
from dotenv import load_dotenv
from modules import GoogleCalendarManager, GoogleSheet, EmailNotification

load_dotenv()

WORKBOOK = os.getenv('WORKBOOK')
WORKSHEET = os.getenv('WORKSHEET')
CALENDAR_ID = os.getenv('CALENDAR_ID')

gsheet = GoogleSheet(workbook=WORKBOOK, worksheet=WORKSHEET)
gcalendar = GoogleCalendarManager()
email = EmailNotification()

gsheet.setConection()
df = gsheet.getRecords()

try:
    df = df[(df['Inicio'].notna()) & (df['Inicio'] != "")]

    # se tranforma la fecha a datetime
    df['Fecha'] = pd.to_datetime(df['Fecha'], errors='coerce', infer_datetime_format=True)

    # se crean las columnas de start y end datetime
    df['start_datetime'] = df.apply(
        lambda row: pd.Timestamp.combine(row['Fecha'], pd.to_datetime(row['Inicio'], format="%H:%M").time()),
        axis=1
    )
    df['end_datetime'] = df.apply(
        lambda row: pd.Timestamp.combine(row['Fecha'], pd.to_datetime(row['Fin'], format="%H:%M").time()),
        axis=1
    )

    df['start_iso'] = df['start_datetime'].apply(lambda x: x.strftime("%Y-%m-%dT%H:%M:%S-06:00"))
    df['end_iso'] = df['end_datetime'].apply(lambda x: x.strftime("%Y-%m-%dT%H:%M:%S-06:00"))

except Exception as error:
    print('error:', error)
    email.sendNotification(
        subject="Error al obtener el Dataframe.",
        body=error
    )
    exit()

event_created = False
body = ""
for i, row in df.iterrows():
    match_name = f"{row['Local']} vs {row['Visitante']} ⚽️"
    event_data = {
        "summary": match_name,
        "start": {
            "dateTime": row['start_iso'],
            "timeZone": "America/Mexico_City",
        },
        "end": {
            "dateTime": row['end_iso'],
            "timeZone": "America/Mexico_City",
        },
    }

    if not gcalendar.event_exists(CALENDAR_ID, match_name, row['start_iso'], row['end_iso']):
        gcalendar.create_event(
            event_data=event_data,
            calendar_id=CALENDAR_ID
        )
        event = f"Nuevo evento: {match_name} el dia {row['start_datetime']}"
        print(event)
        body += event
        body += '\n'
        event_created = True

if event_created:
    email.sendNotification(
        subject="Nuevos Partidos 🎉 - Google Calendar",
        body=body
    )
else:
    print("No se agregaron eventos")
