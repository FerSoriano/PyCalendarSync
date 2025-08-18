# from datetime import datetime
import os
from dotenv import load_dotenv
from google.oauth2 import service_account
from googleapiclient.discovery import build
from .email import EmailNotification

email = EmailNotification()
load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/calendar"]


class GoogleCalendarService():
    def __init__(self):
        self.service = self._authenticate()

    def _authenticate(self):
        try:
            creds = service_account.Credentials.from_service_account_file(
                os.getenv('SERVICEACCOUNT'), scopes=SCOPES
            )
            return build("calendar", "v3", credentials=creds)

        except Exception as error:
            error_message = "Error al autenticar la cuenta de servicio."
            print(error)
            email.sendNotification(
                    subject=error_message,
                    body=error
                )
            raise


class GoogleCalendarManager(GoogleCalendarService):
    def __init__(self):
        super().__init__()

    def create_event(self, event_data, calendar_id):
        event = self.service.events().insert(
            calendarId=calendar_id,
            body=event_data
        ).execute()
        return event

    def event_exists(self, calendar_id, summary, start_date, end_date):
        events_result = self.service.events().list(
            calendarId=calendar_id,
            timeMin=start_date,
            timeMax=end_date,
            singleEvents=True,
            orderBy="startTime"
        ).execute()

        events = events_result.get('items', [])

        for event in events:
            if event.get('summary') == summary:
                return True
        return False
