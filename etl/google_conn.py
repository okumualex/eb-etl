import gspread
from google.oauth2.service_account import Credentials
from gspread.exceptions import APIError, WorksheetNotFound, SpreadsheetNotFound

def connect_to_google_sheet(credentials_file, spreadsheet_name:str, worksheet_name:str):
    try:
        # Define the scope for Google Sheets API
        scope = ['https://www.googleapis.com/auth/spreadsheets', 'https://www.googleapis.com/auth/drive']
        
        # Load credentials from the service account file
        creds = Credentials.from_service_account_file(credentials_file, scopes=scope)
        
        # Authorize the client
        client = gspread.authorize(creds)
        
        # Open the spreadsheet by name
        sheet = client.open(spreadsheet_name)
        worksheet = sheet.worksheet(worksheet_name)
        
        return worksheet
    
    except FileNotFoundError:
        print(f"Error: The credentials file '{credentials_file}' was not found.")
    except SpreadsheetNotFound:
        print(f"Error: The spreadsheet '{spreadsheet_name}' was not found.")
    except WorksheetNotFound:
        print(f"Error: The spreadsheet '{worksheet_name}' was not found.")
    except APIError as e:
        print(f"API Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    
    return None