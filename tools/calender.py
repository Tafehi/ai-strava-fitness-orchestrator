from mcp.server.fastmcp import FastMCP
import os
import datetime
from typing import List, Dict
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
# Initialize MCP
mcp = FastMCP("calendar", host="localhost", port=8001)

SCOPES = ['https://www.googleapis.com/auth/calendar']

def get_google_service():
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
    return build('calendar', 'v3', credentials=creds)

def get_calendar_events() -> List[Dict]:
    service = get_google_service()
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

def add_calendar_event(summary: str, start_time: str, end_time: str) -> Dict:
    service = get_google_service()
    event = {
        'summary': summary,
        'start': {
            'dateTime': start_time,
            'timeZone': 'Europe/Oslo',
        },
        'end': {
            'dateTime': end_time,
            'timeZone': 'Europe/Oslo',
        },
    }
    created_event = service.events().insert(calendarId='primary', body=event).execute()
    return {
        "summary": created_event.get("summary"),
        "link": created_event.get("htmlLink")
    }


@mcp.tool()
async def calendar() -> List[Dict]:
    return get_calendar_events()

@mcp.tool()
async def add_event(summary: str, start_time: str, end_time: str) -> Dict:
    return add_calendar_event(summary, start_time, end_time)

if __name__ == "__main__":
    print("Starting Calendar MCP server on http://localhost:8001/mcp/")
    mcp.run(transport="streamable-http")
