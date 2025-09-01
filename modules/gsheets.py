import os
import inspect
import pandas as pd
from datetime import datetime
import gspread

from dotenv import load_dotenv
from .email import EmailNotification

email = EmailNotification()
load_dotenv()


class GoogleConnection():
    """
    Se settea la cuenta de servicio de google.
    """
    def __init__(self) -> None:
        self.service_account = os.getenv('SERVICEACCOUNT')

    def setConection(self):
        try:
            self.gc = gspread.service_account(filename=self.service_account)
        except gspread.exceptions.APIError as e:
            method_name = inspect.currentframe().f_code.co_name  # Obtener el nombre del método actual
            email.sendNotification(
                "Error en la conexion a Google Sheets.",
                body=f"Error en el metodo: {method_name}\n{e}"
            )
            print(f"Error de API de Google Sheets: {e}")


class GoogleSheet(GoogleConnection):
    def __init__(self, workbook: str, worksheet: str):
        super().__init__()
        self.workbook = workbook
        self.worksheet = worksheet
        self.today = str(datetime.today().strftime('%Y-%m-%d'))
        self.datetime = datetime.today().strftime("%d/%m/%Y %H:%M:%S")

    def getRecords(self) -> pd.DataFrame:
        try:
            wb = self.gc.open(self.workbook)
            ws = wb.worksheet(self.worksheet)
            records = ws.get_all_records(head=1)
            self.df = pd.DataFrame(records)
            return self.df[self.df["En_Calendario"] == "FALSE"]
        except gspread.exceptions.APIError as e:
            method_name = inspect.currentframe().f_code.co_name  # Obtener el nombre del método actual
            email.sendNotification(
                subject="Error al intentar obtener los datos de la tabla en Google Sheet",
                body=f"Error en el metodo: {method_name}\n{e}"
            )
            print(f"Error de API de Google Sheets: {e}")
