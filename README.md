# 🏃‍♂️ Personal AI Coach with LangChain, LangGraph, MCP & Streamlit

This project is a **smart personal training assistant** powered by **LangChain**, **LangGraph**, and the **Multi-Component Protocol (MCP)**. It analyzes your **Strava activity history**, checks your **Google Calendar availability**, and considers **real-time weather conditions** to suggest **personalized training activities**—all through an intuitive **Streamlit interface**.

Whether you're a casual runner or a dedicated athlete, this AI-powered coach helps you train smarter by integrating multiple data sources and LLMs into a cohesive, modular system.

---

## 🎯 Purpose

This repository demonstrates how to build a scalable, personalized AI assistant that:

- Uses **LangChain** for chaining logic  
- Leverages **LangGraph** for graph-based orchestration  
- Employs **MCP** for distributed tool routing  
- Presents a clean and interactive **Streamlit UI**

You can inspect tool usage and prompt flow using the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector="center">)

<p>
  <img src="./pic/01.png" alt="Fig. 01 - screenshot of AI-powered app with MCP server" width="1100" height="600"/>
</p>

---

## 🔐 Security Through Prompt Engineering

This application embeds strict safety protocols using **system-level prompt engineering** to ensure responsible AI behavior and data protection.

### ✅ Why Prompt Engineering?

LLMs can inadvertently expose:

- Internal logic or source code  
- Exception traces or debug messages  
- Sensitive credentials or API keys  

To mitigate this, a **universal system prompt** governs model behavior across all tools and agents.

<p align="center">
  <img src="./pic/02.png" alt="Fig. 02 - screenshot of LLM Security Improvement using Smart Prompts" width="700" height="700"/>
</p>

### 📌 Benefits

- Prevents accidental leakage of sensitive implementation details  
- Ensures compliance with internal security policies  
- Enhances trust and safety in LLM-powered applications  

---

## 🧱 Project Structure
```bash
.
├── documents
│   └── latest
│       ├── agents
├── main.py
├── mcp_server
│   ├── __init__.py
│   └── client.py
├── models
│   ├── __init__.py
│   ├── bedrock_model.py
│   └── ollama_model.py
├── pyproject.toml
├── README.md
├── requirements.txt
├── tools
│   ├── __init__.py
│   ├── calender.py
│   ├── promptGen.py
│   ├── strava_api.py
│   └── weather_api.py
└── uv.lock
```
---


### 🚀 Features

✅ Streamlit frontend for user interaction
✅ MCP client routes tasks to appropriate agents
✅ LangChain + LangGraph for orchestration and LLM integration
✅ Ollama & AWS Bedrock as LLM providers
✅ Tool agents for:
 - Weather information
 - Strava activity reports
 - Calendar-based scheduling
---
### 📦 Installation

1. Install dependencies using uv:
```bash
uv init .
uv pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
```
---

### Populate .env with your configuration:
```bash
## AWS configuration
AWS_ACCESS_KEY_ID=""
AWS_SECRET_ACCESS_KEY=""
AWS_SESSION_TOKEN=""
AWS_REGION="eu-west-1"

## Weather API configuration
WEATHER_URL="https://api.weatherapi.com/v1/current.json"
WEATHER_API_KEY=""

## Web search API configuration
WEB_SEARCH_API_KEY=""

## Strava API configuration
STRAVA_CLIENT_ID=""
STRAVA_CLIENT_SECRET=""
STRAVA_ACCESS_TOKEN=""
STRAVA_END_POINT="https://www.strava.com/api/v3/athlete"

## Google Calendar OAuth
GOOGLE_CLIENT_ID="YOUR_GOOGLE_CLIENT_ID_HERE"
GOOGLE_CLIENT_SECRET="YOUR_GOOGLE_CLIENT_SECRET_HERE"
OAUTH_CALLBACK_PORT=8080
CALENDAR_SCOPES="https://www.googleapis.com/auth/calendar"
```
---
### 🧠 LLM Models
Ollama

llama3.2:latest (default)
orionstar/orion14b-q4:latest
prompt/hermes-2-pro

AWS Bedrock

anthropic.claude-3-7-sonnet-20250219-v1:0
mistral.mixtral-8x7b-instruct-v0:1
anthropic.claude-3-haiku-20240307-v1:0

Models can be switched dynamically via the Streamlit UI.
---
### 🔀 MCP Client Routing
Defined in mcp_server/client.py using MultiServerMCPClient:

```bash
mcp_client = MultiServerMCPClient(
    {
        "calendar": {
            "url": "http://localhost:8001/mcp/",
            "transport": "streamable_http",
        },
        "strava": {
            "url": "http://localhost:8002/mcp/",
            "transport": "streamable_http",
        },
        "weather": {
            "url": "http://localhost:8003/mcp/",
            "transport": "streamable_http",
        },
        "promptgen": {
            "url": "http://localhost:8004/mcp/",
            "transport": "streamable_http",
        },
    }
)

```
---

### 🛠️ Coach Modules

#### 🚴 strava_api.py

- Fetches athlete data from Strava
Provides:

- Full report of latest activities
- List of activities with name, distance, etc.
- Summary and progress highlights


#### 🌦️ weather_api.py

- Returns weather data for a given city:
```bash
{
  "city": "Oslo",
  "country": "Norway",
  "latitude": 59.91,
  "longitude": 10.75,
  "last_updated": "2025-07-23 12:00",
  "temperature_c": 22.5,
  "condition": "Partly cloudy",
  "wind_kph": 15.0
}

```

#### 📅 calender.py

- Fetches events from Google Calendar
- Suggests optimal time slots for physical activity
---

### 🖥️ Running the App
Start the Streamlit frontend:
```bash
streamlit run main.py

```
---

### 🔮 Future Improvements

Add memory to MCP server
Add memory to LLM agents for personalized long-term context