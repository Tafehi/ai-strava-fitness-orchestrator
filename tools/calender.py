from mcp.server.fastmcp import FastMCP

# Initialize MCP
mcp = FastMCP("calendar", host="localhost", port=8001)



from mcp.server.fastmcp import FastMCP
from bs4 import BeautifulSoup
import os
import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Initialize MCP
mcp = FastMCP("calendar", host="localhost", port=8001)

SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def get_calendar_events():
    """Fetches the next 10 events from Google Calendar."""
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    service = build('calendar', 'v3', credentials=creds)
    now = datetime.datetime.utcnow().isoformat() + 'Z'
    events_result = service.events().list(calendarId='primary', timeMin=now,
                                          maxResults=10, singleEvents=True,
                                          orderBy='startTime').execute()
    events = events_result.get('items', [])
    return [
        {
            "summary": event.get("summary"),
            "start": event["start"].get("dateTime", event["start"].get("date")),
            "end": event["end"].get("dateTime", event["end"].get("date"))
        }
        for event in events
    ]

@mcp.tool()
async def calendar() -> list:
    """
    Fetch all data from calendar.
    Returns:
        list: A list of events with details like exact time and date.
    """
    return get_calendar_events()

if __name__ == "__main__":
    print("Starting Calendar MCP server on http://localhost:8001/mcp/")
    mcp.run(transport="streamable-http")
