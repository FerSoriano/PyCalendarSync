# PyCalendarSync

Automatización para crear eventos en Google Calendar a partir de registros en Google Sheets.

## Descripción

**PyCalendarSync** es un proyecto personal desarrollado para automatizar la creación de eventos en Google Calendar usando los datos de una hoja de cálculo de Google Sheets. En este ejemplo, el archivo contiene los próximos partidos de las mejores ligas de Europa, pero el sistema puede adaptarse fácilmente para cualquier tipo de evento.

El objetivo principal es practicar la integración de APIs de Google y automatizar tareas repetitivas.

## Características

- Lee registros desde Google Sheets usando una cuenta de servicio.
- Crea eventos en Google Calendar si no existen previamente.
- Envía notificaciones por correo electrónico sobre los eventos creados.
- Configuración sencilla mediante archivo `.env`.

## Estructura del proyecto

```
.env
main.py
requirements.txt
modules/
    __init__.py
    email.py
    gcalendar.py
    gsheets.py
```

## Requisitos

- Python 3.12+
- Credenciales de cuenta de servicio de Google (JSON)
- Acceso a Google Sheets y Google Calendar
- Configuración de variables en `.env`

Instala las dependencias con:

```sh
pip install -r requirements.txt
```

## Configuración

1. Crea un archivo `.env` con las siguientes variables:

   ```
   EMAIL=tu_email@gmail.com
   PASSWORD=tu_contraseña_app
   RECEIVER=destinatario@gmail.com
   SERVICEACCOUNT='/ruta/a/tu/key.json'
   WORKBOOK='Nombre de tu Google Sheet'
   WORKSHEET='Nombre de la hoja'
   CALENDAR_ID='tu_calendar_id@group.calendar.google.com'
   ```

2. Comparte tu Google Sheet con el correo de la cuenta de servicio.

## Uso

Ejecuta el script principal:

```sh
python main.py
```

El script leerá los registros de la hoja de cálculo, creará los eventos en Google Calendar y enviará una notificación por correo electrónico con los eventos agregados.

## Adaptación

Puedes modificar el contenido de la hoja de cálculo y el formato de los eventos para adaptarlo a cualquier tipo de evento que desees automatizar.

---

**Archivos principales:**

- [main.py](main.py)
- [modules/email.py](modules/email.py)
- [modules/gcalendar.py](modules/gcalendar.py)
- [modules/gsheets.py](modules/gsheets.py)
