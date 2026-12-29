<!-- ====================================================== -->
<!--                     HERO BANNER                        -->
<!-- ====================================================== -->

<div align="center">

<img
  src="https://capsule-render.vercel.app/api?type=waving&color=0:0B172C,50:08786F,100:0D9488&height=230&section=header&text=TravelAssist%20AI&fontSize=55&fontColor=FFFFFF&animation=fadeIn&fontAlignY=35&desc=Travel%20smarter.%20Explore%20further.&descAlignY=57&descSize=19"
  alt="TravelAssist AI Banner"
  width="100%"
/>

# 🌍 Your Intelligent Travel Companion

**An end-to-end agentic AI travel planning application with
dynamic tool calling, persistent conversational memory,
secure authentication and a premium glassmorphism interface.**

<br>

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_Application-08786F?style=for-the-badge&logo=render&logoColor=white)](https://travelassist-ai.onrender.com)
[![GitHub](https://img.shields.io/badge/GitHub-Source_Code-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Balajibalu7899/ai-travel-assistant)
[![API Documentation](https://img.shields.io/badge/API-Swagger_UI-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)](https://travelassist-ai.onrender.com/docs)
[![Deployment](https://img.shields.io/badge/Deployment-Deployed-22C55E?style=for-the-badge)](https://travelassist-ai.onrender.com)

<br>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Agentic_AI-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Memory-7C3AED?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLM-F55036?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-Auth-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white)

<br>

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-Async-D71F00?style=flat-square)
![Alembic](https://img.shields.io/badge/Alembic-Migrations-59666C?style=flat-square)
![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Ruff](https://img.shields.io/badge/Ruff-Code_Quality-FCC21B?style=flat-square&logo=ruff&logoColor=black)
![UV](https://img.shields.io/badge/UV-Package_Manager-DE5FE9?style=flat-square&logo=uv&logoColor=white)
![Render](https://img.shields.io/badge/Render-Cloud_Hosting-000000?style=flat-square&logo=render&logoColor=white)

<br>

[Live Demo](https://travelassist-ai.onrender.com) •
[Features](#-key-features) •
[Showcase](#-application-showcase) •
[Architecture](#-system-architecture) •
[Installation](#-getting-started) •
[API](#-api-reference)

</div>

> **Live Demo Notice:** TravelAssist AI is hosted on Render's
> free tier. The first request after inactivity may take
> 50 seconds or longer due to cold-start behavior.
> Authentication is required to use the AI assistant.

---

## 🌍 Overview

**TravelAssist AI** is a full-stack agentic AI application
designed to simplify travel planning through natural
language conversations.

The application combines large language model reasoning,
12 custom AI tools, asynchronous backend services and
persistent database-backed memory to deliver personalized
travel assistance.

Unlike a traditional chatbot that relies solely on
generated text, TravelAssist AI can dynamically select
and execute tools to retrieve information, perform
calculations and manage persistent travel itineraries.

Users can discover destinations, compare travel options,
check weather conditions, convert currencies, estimate
travel expenses and create personalized itineraries
through a single conversational interface.

### Project Highlights

<div align="center">

<table>
  <tr>
    <td align="center" width="25%">
      <h2>🤖</h2>
      <strong>Agentic AI</strong>
      <br>
      12 custom AI tools
    </td>
    <td align="center" width="25%">
      <h2>🧠</h2>
      <strong>Persistent Memory</strong>
      <br>
      PostgreSQL checkpoints
    </td>
    <td align="center" width="25%">
      <h2>🔐</h2>
      <strong>Authentication</strong>
      <br>
      User-isolated data
    </td>
    <td align="center" width="25%">
      <h2>☁️</h2>
      <strong>Cloud Deployment</strong>
      <br>
      Public HTTPS application
    </td>
  </tr>
</table>

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Application Showcase](#-application-showcase)
- [System Architecture](#-system-architecture)
- [Agent Execution Workflow](#-agent-execution-workflow)
- [Custom AI Tools](#-custom-ai-tools)
- [Persistent Conversational Memory](#-persistent-conversational-memory)
- [Authentication and Security](#-authentication-and-security)
- [Asynchronous Resource Management](#-asynchronous-resource-management)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Environment Variables](#-environment-variables)
- [API Reference](#-api-reference)
- [Example Prompts](#-example-prompts)
- [Testing and Code Quality](#-testing-and-code-quality)
- [Deployment](#-deployment)
- [Design Decisions](#-design-decisions)
- [Limitations](#-limitations)
- [Future Enhancements](#-future-enhancements)
- [Engineering Highlights](#-engineering-highlights)

---

## ✨ Key Features

### 🤖 Intelligent Travel Agent

- Natural language travel planning.
- Dynamic selection of 12 custom AI tools.
- Destination discovery and comparison.
- Personalized itinerary generation.
- Context-aware travel recommendations.
- Multi-step agent execution.
- LLM integration through Groq.

### 🌐 Travel Information

- Weather information retrieval.
- Currency conversion.
- Travel budget estimation.
- Destination information.
- Travel expense calculations.
- External API integrations.
- Database-backed travel information.

### 🧠 Persistent Memory

- PostgreSQL-backed LangGraph checkpoints.
- Context-aware follow-up questions.
- Conversation restoration after browser refresh.
- Independent conversation threads.
- Persistent conversation history.
- User-specific memory isolation.

### 💬 Conversation Management

- Create new conversations.
- Open previous conversations.
- Search loaded conversation titles.
- Rename existing conversations.
- Delete conversations and checkpoint data.
- Date-based conversation history grouping.
- Restore the previously opened conversation.

### 🔐 Authentication

- Supabase email authentication.
- User registration.
- Email verification support.
- Sign-in and sign-out.
- Bearer token validation.
- Protected API endpoints.
- User ownership enforcement.
- User profile synchronization.

### 🎨 Premium User Interface

- Animated glassmorphism design.
- Persistent light and dark themes.
- Collapsible desktop sidebar.
- Responsive mobile navigation.
- Interactive travel suggestion cards.
- Animated typing indicators.
- Markdown response rendering.
- HTML sanitization using DOMPurify.

### 🗺️ Itinerary Management

- Personalized travel itineraries.
- Database-backed persistence.
- Save travel plans.
- Retrieve saved itineraries.
- User-specific travel records.
- Independent itinerary storage.

### ⚡ User Experience

- Conversation loading skeletons.
- Animated send button.
- Copy assistant responses.
- Toast notifications.
- Scroll-to-latest control.
- Password visibility toggle.
- Reduced-motion accessibility support.

### ☁️ Cloud Deployment

- Public HTTPS application.
- Render cloud hosting.
- Blueprint-based deployment configuration.
- GitHub-based continuous deployment.
- External PostgreSQL persistence.
- Environment-based credential management.

---

## 📸 Application Showcase

TravelAssist AI features a responsive glassmorphism
interface with animated gradients, translucent surfaces,
high-contrast typography and persistent theme preferences.

### ☀️ Light Mode & 🌙 Dark Mode

<table>
  <tr>
    <td align="center" width="50%">
      <img
        src="docs/screenshots/light-mode.png"
        alt="TravelAssist AI Light Mode"
        width="100%"
      />
      <br>
      <strong>Light Mode</strong>
      <br>
      Mint, ice-blue and lavender glass interface
    </td>
    <td align="center" width="50%">
      <img
        src="docs/screenshots/dark-mode.png"
        alt="TravelAssist AI Dark Mode"
        width="100%"
      />
      <br>
      <strong>Dark Mode</strong>
      <br>
      Deep navy and teal glass interface
    </td>
  </tr>
</table>

### 🔐 Authentication & 🤖 AI Assistant

<table>
  <tr>
    <td align="center" width="50%">
      <img
        src="docs/screenshots/authentication.png"
        alt="TravelAssist AI Authentication"
        width="100%"
      />
      <br>
      <strong>Authentication Interface</strong>
      <br>
      Secure sign-in and registration
    </td>
    <td align="center" width="50%">
      <img
        src="docs/screenshots/ai-conversation.png"
        alt="AI Travel Planning Conversation"
        width="100%"
      />
      <br>
      <strong>Agentic AI Conversation</strong>
      <br>
      Context-aware travel assistance
    </td>
  </tr>
</table>

### 🧠 Persistent History & 📱 Mobile Experience

<table>
  <tr>
    <td align="center" width="70%">
      <img
        src="docs/screenshots/conversation-history.png"
        alt="Persistent Conversation History"
        width="100%"
      />
      <br>
      <strong>Conversation Management</strong>
      <br>
      Search, restore, rename and delete conversations
    </td>
    <td align="center" width="30%">
      <img
        src="docs/screenshots/mobile-view.png"
        alt="Responsive Mobile Interface"
        width="220"
      />
      <br>
      <strong>Mobile Interface</strong>
      <br>
      Responsive navigation
    </td>
  </tr>
</table>

<div align="center">

[![Try TravelAssist AI](https://img.shields.io/badge/Try_TravelAssist_AI-Live_Application-08786F?style=for-the-badge)](https://travelassist-ai.onrender.com)

</div>

---

## 🏗️ System Architecture

TravelAssist AI follows a modular, layered architecture
that separates the presentation layer, API and security
layer, AI orchestration, business services and persistence.

The architecture combines asynchronous Python services
with LangChain tool calling and PostgreSQL-backed
LangGraph memory.

```mermaid
%%{init: {
    "theme": "base",
    "themeVariables": {
        "background": "#0B1628",
        "primaryColor": "#142D42",
        "primaryTextColor": "#FFFFFF",
        "primaryBorderColor": "#2DD4BF",
        "lineColor": "#7895B2",
        "secondaryColor": "#172B40",
        "tertiaryColor": "#172B40",
        "fontFamily": "Arial",
        "fontSize": "14px",
        "clusterBkg": "#101E32",
        "clusterBorder": "#36536A",
        "edgeLabelBackground": "#172B40",
        "textColor": "#FFFFFF"
    },
    "flowchart": {
        "curve": "basis",
        "nodeSpacing": 35,
        "rankSpacing": 55,
        "padding": 18
    }
}}%%

flowchart TD

    USER(["🌍 Traveler"])

    subgraph PRESENTATION["01 · PRESENTATION LAYER"]
        direction LR

        WEB["🖥️ Premium Glass UI<br/>HTML · CSS · JavaScript"]

        LOGIN["🔐 Authentication UI"]

        CHAT["💬 Conversation Workspace"]
    end

    subgraph SECURITY["02 · API AND SECURITY LAYER"]
        direction LR

        API["⚡ FastAPI<br/>Async REST API"]

        AUTH["🛡️ Authentication Dependency<br/>Access Token Validation"]

        SUPA["Supabase Auth<br/>Identity Management"]
    end

    subgraph AI["03 · AGENTIC AI LAYER"]
        direction LR

        LLM["🚀 Groq Inference<br/>GPT-OSS 120B"]

        AGENT["🤖 LangChain Agent<br/>Reasoning and Tool Selection"]

        GRAPH["🧠 LangGraph<br/>Persistent Agent State"]
    end

    subgraph BUSINESS["04 · TOOLS AND BUSINESS SERVICES"]
        direction TB

        TOOLS["🧰 12 Custom Travel Tools"]

        subgraph SERVICE_GROUP["Travel Services"]
            direction LR

            WEATHER["🌤️ Weather"]

            CURRENCY["💱 Currency"]

            BUDGET["💰 Budget"]

            DESTINATION["📍 Destination"]

            ITINERARY["🗺️ Itinerary"]
        end

        CONVERSATION["💬 Conversation Service"]
    end

    subgraph EXTERNAL["EXTERNAL SERVICES"]
        direction LR

        WEATHER_API["🌦️ Weather API"]

        CURRENCY_API["💵 Exchange Rate API"]
    end

    subgraph DATA["05 · PERSISTENCE LAYER"]
        direction TB

        ORM["SQLAlchemy Async<br/>Connection Pool"]

        SAVER["AsyncPostgresSaver<br/>Checkpoint Manager"]

        DB[("🐘 Supabase PostgreSQL")]

        RECORDS["Application Schema<br/>Users · Itineraries · Conversations"]

        CHECKPOINTS["Agent Memory Schema<br/>Persistent Checkpoints"]
    end

    USER --> WEB

    WEB --> LOGIN
    WEB --> CHAT

    LOGIN <-->|Session| SUPA

    CHAT -->|Bearer Token| API

    API --> AUTH

    AUTH <-->|Validate Identity| SUPA

    AUTH -->|Synchronize User| ORM

    API --> AGENT

    API --> CONVERSATION

    API -->|Restore State| GRAPH

    AGENT <-->|Model Inference| LLM

    AGENT <--> GRAPH

    AGENT <-->|Tool Calls| TOOLS

    TOOLS --> WEATHER
    TOOLS --> CURRENCY
    TOOLS --> BUDGET
    TOOLS --> DESTINATION
    TOOLS --> ITINERARY

    WEATHER <--> WEATHER_API

    CURRENCY <--> CURRENCY_API

    DESTINATION --> ORM

    ITINERARY --> ORM

    CONVERSATION --> ORM

    GRAPH <--> SAVER

    ORM <--> DB

    SAVER <--> DB

    DB --- RECORDS

    DB --- CHECKPOINTS

    classDef user fill:#08786F,stroke:#5EEAD4,color:#FFFFFF,stroke-width:2px;

    classDef frontend fill:#143D40,stroke:#2DD4BF,color:#FFFFFF,stroke-width:1.5px;

    classDef backend fill:#172F50,stroke:#60A5FA,color:#FFFFFF,stroke-width:1.5px;

    classDef ai fill:#30244D,stroke:#A78BFA,color:#FFFFFF,stroke-width:1.5px;

    classDef llm fill:#472A22,stroke:#FB923C,color:#FFFFFF,stroke-width:1.5px;

    classDef service fill:#40351D,stroke:#FBBF24,color:#FFFFFF,stroke-width:1.5px;

    classDef database fill:#123B35,stroke:#34D399,color:#FFFFFF,stroke-width:1.5px;

    classDef external fill:#23354D,stroke:#38BDF8,color:#FFFFFF,stroke-width:1.5px;

    class USER user;

    class WEB,LOGIN,CHAT frontend;

    class API,AUTH,ORM backend;

    class AGENT,GRAPH,SAVER ai;

    class LLM llm;

    class TOOLS,WEATHER,CURRENCY,BUDGET,DESTINATION,ITINERARY,CONVERSATION service;

    class SUPA,DB,RECORDS,CHECKPOINTS database;

    class WEATHER_API,CURRENCY_API external;

    style PRESENTATION fill:#102A30,stroke:#2DD4BF,color:#FFFFFF,stroke-width:2px

    style SECURITY fill:#102238,stroke:#60A5FA,color:#FFFFFF,stroke-width:2px

    style AI fill:#211D38,stroke:#A78BFA,color:#FFFFFF,stroke-width:2px

    style BUSINESS fill:#29251C,stroke:#FBBF24,color:#FFFFFF,stroke-width:2px

    style SERVICE_GROUP fill:#332B1E,stroke:#A88B40,color:#FFFFFF

    style EXTERNAL fill:#14273A,stroke:#38BDF8,color:#FFFFFF

    style DATA fill:#102C2A,stroke:#34D399,color:#FFFFFF,stroke-width:2px
```

### Architecture Responsibilities

| Layer             | Technology             | Responsibility                            |
| ----------------- | ---------------------- | ----------------------------------------- |
| Presentation      | HTML, CSS, JavaScript  | User interface and interaction            |
| API               | FastAPI                | REST endpoints and validation             |
| Security          | Supabase Auth          | Identity and access control               |
| Agentic AI        | LangChain, Groq        | Reasoning and dynamic tool selection      |
| Agent State       | LangGraph              | Persistent conversational state           |
| Business Services | Python, HTTPX          | Travel operations and API integrations    |
| Persistence       | PostgreSQL, SQLAlchemy | Application data and conversation storage |
| Deployment        | Render, GitHub         | Cloud hosting and continuous deployment   |

---

## 🤖 Agent Execution Workflow

The AI agent dynamically determines whether a travel
request can be answered directly or requires one or
more tool calls.

Tool results are returned to the language model for
further reasoning before the final response is generated.

```mermaid
%%{init: {
    "theme": "base",
    "themeVariables": {
        "primaryTextColor": "#FFFFFF",
        "lineColor": "#7895B2",
        "fontFamily": "Arial",
        "edgeLabelBackground": "#172B40",
        "fontSize": "14px"
    },
    "flowchart": {
        "curve": "basis",
        "nodeSpacing": 45,
        "rankSpacing": 45
    }
}}%%

flowchart TD

    START(["🌍 User Travel Query"])

    API["⚡ FastAPI Chat Endpoint<br/>Validate Request"]

    AUTH["🛡️ Authentication<br/>Verify Conversation Ownership"]

    MEMORY["🧠 Restore Conversation Context<br/>LangGraph Checkpointer"]

    MODEL["🚀 Groq LLM<br/>Interpret Request and Reason"]

    DECISION{"Tool Required?"}

    TOOL["🧰 Execute Selected Tool"]

    SERVICE["⚙️ Business Service<br/>External API or Database"]

    RESULT["📦 Return Tool Result"]

    ANSWER["✨ Generate Final Answer"]

    SAVE[("🐘 Persist Conversation State")]

    RENDER["🖥️ Render Markdown Response"]

    FINISH(["✅ Context-Aware Travel Assistance"])

    START --> API

    API --> AUTH

    AUTH --> MEMORY

    MEMORY --> MODEL

    MODEL --> DECISION

    DECISION -->|Yes| TOOL

    TOOL --> SERVICE

    SERVICE --> RESULT

    RESULT -->|Continue Reasoning| MODEL

    DECISION -->|No| ANSWER

    ANSWER --> SAVE

    SAVE --> RENDER

    RENDER --> FINISH

    classDef terminal fill:#08786F,stroke:#5EEAD4,color:#FFFFFF,stroke-width:2px;

    classDef backend fill:#172F50,stroke:#60A5FA,color:#FFFFFF,stroke-width:1.5px;

    classDef memory fill:#123B35,stroke:#34D399,color:#FFFFFF,stroke-width:1.5px;

    classDef ai fill:#30244D,stroke:#A78BFA,color:#FFFFFF,stroke-width:1.5px;

    classDef tool fill:#40351D,stroke:#FBBF24,color:#FFFFFF,stroke-width:1.5px;

    classDef frontend fill:#143D40,stroke:#2DD4BF,color:#FFFFFF,stroke-width:1.5px;

    class START,FINISH terminal;

    class API,AUTH backend;

    class MEMORY,SAVE memory;

    class MODEL,ANSWER ai;

    class DECISION,TOOL,SERVICE,RESULT tool;

    class RENDER frontend;
```

### Example Agent Execution

Consider the following travel request:

> Plan a three-day Singapore vacation within my budget.

Depending on the information provided, the agent can:

1. Interpret the user's travel requirements.
2. Retrieve relevant destination information.
3. Determine whether additional information is needed.
4. Invoke appropriate weather or currency tools.
5. Estimate travel expenses.
6. Generate a personalized itinerary.
7. Save the itinerary when requested.
8. Preserve conversation context for follow-up questions.

The execution path is determined dynamically by the
agent based on the user request and available tools.

---

## 🧰 Custom AI Tools

TravelAssist AI integrates 12 custom LangChain tools
that extend the capabilities of the underlying
language model beyond text generation.

The tool definitions are centralized in:

```text
app/agents/tools.py
```

<div align="center">

<table>
  <tr>
    <td align="center" width="33%">
      <h2>📍</h2>
      <strong>Destination Discovery</strong>
      <br><br>
      Explore and compare travel destinations.
    </td>
    <td align="center" width="33%">
      <h2>🌤️</h2>
      <strong>Weather Information</strong>
      <br><br>
      Retrieve weather information for travel planning.
    </td>
    <td align="center" width="33%">
      <h2>💱</h2>
      <strong>Currency Conversion</strong>
      <br><br>
      Convert monetary values between supported currencies.
    </td>
  </tr>
  <tr>
    <td align="center">
      <h2>💰</h2>
      <strong>Budget Estimation</strong>
      <br><br>
      Calculate estimated travel costs and expenses.
    </td>
    <td align="center">
      <h2>🗺️</h2>
      <strong>Itinerary Planning</strong>
      <br><br>
      Assist with personalized travel schedules and activities.
    </td>
    <td align="center">
      <h2>💾</h2>
      <strong>Itinerary Management</strong>
      <br><br>
      Save and retrieve persistent user-specific travel plans.
    </td>
  </tr>
</table>

</div>

### Tool Integration Architecture

```mermaid
%%{init: {
    "theme": "base",
    "themeVariables": {
        "primaryTextColor": "#FFFFFF",
        "lineColor": "#7895B2",
        "fontFamily": "Arial"
    }
}}%%

flowchart TD

    AGENT["🤖 LangChain Agent"]

    REGISTRY["12 Custom Travel Tools"]

    AGENT <--> REGISTRY

    REGISTRY --> DEST["📍 Destination Tools"]

    REGISTRY --> WEATHER["🌤️ Weather Tools"]

    REGISTRY --> CURRENCY["💱 Currency Tools"]

    REGISTRY --> BUDGET["💰 Budget Tools"]

    REGISTRY --> ITINERARY["🗺️ Itinerary Tools"]

    DEST --> DS["Destination Service"]

    WEATHER --> WS["Weather Service"]

    CURRENCY --> CS["Currency Service"]

    BUDGET --> BS["Budget Service"]

    ITINERARY --> IS["Itinerary Service"]

    DS --> DB[("PostgreSQL")]

    IS --> DB

    WS --> WA["Weather API"]

    CS --> CA["Currency API"]

    BS --> CALC["Budget Calculations"]

    classDef agent fill:#30244D,stroke:#A78BFA,color:#FFFFFF;

    classDef tool fill:#143D40,stroke:#2DD4BF,color:#FFFFFF;

    classDef service fill:#40351D,stroke:#FBBF24,color:#FFFFFF;

    classDef data fill:#123B35,stroke:#34D399,color:#FFFFFF;

    class AGENT,REGISTRY agent;

    class DEST,WEATHER,CURRENCY,BUDGET,ITINERARY tool;

    class DS,WS,CS,BS,IS service;

    class DB,WA,CA,CALC data;
```

The tool layer delegates business logic to dedicated
service modules, maintaining separation between AI
orchestration and application operations.

---

## 🧠 Persistent Conversational Memory

TravelAssist AI uses LangGraph with PostgreSQL-backed
checkpoints to preserve conversational state across
browser sessions and application restarts.

Conversation history is not limited to temporary
in-memory storage.

Each authenticated conversation receives a unique,
user-scoped checkpoint thread identifier.

```text
user_id:thread_id
```

### Memory Architecture

```mermaid
%%{init: {
    "theme": "base",
    "themeVariables": {
        "primaryTextColor": "#FFFFFF",
        "lineColor": "#7895B2",
        "fontFamily": "Arial"
    },
    "flowchart": {
        "curve": "basis",
        "nodeSpacing": 35,
        "rankSpacing": 50
    }
}}%%

flowchart TD

    USER["🔐 Authenticated User"]

    CHAT["💬 Conversation UUID"]

    THREAD["User-Scoped Thread Identifier<br/>user_id : thread_id"]

    AGENT["🤖 LangChain Agent"]

    STATE["🧠 LangGraph State"]

    SAVER["AsyncPostgresSaver"]

    subgraph DB["🐘 Supabase PostgreSQL"]
        direction LR

        METADATA[("Application Data<br/>Conversation Metadata")]

        subgraph MEMORY["agent_memory Schema"]
            direction TB

            CHECKPOINTS[("checkpoints")]

            BLOBS[("checkpoint_blobs")]

            WRITES[("checkpoint_writes")]
        end
    end

    USER --> THREAD

    CHAT --> THREAD

    USER --> METADATA

    CHAT --> METADATA

    THREAD --> AGENT

    AGENT <--> STATE

    STATE <--> SAVER

    SAVER <--> CHECKPOINTS

    SAVER <--> BLOBS

    SAVER <--> WRITES

    classDef identity fill:#172F50,stroke:#60A5FA,color:#FFFFFF;

    classDef agent fill:#30244D,stroke:#A78BFA,color:#FFFFFF;

    classDef data fill:#123B35,stroke:#34D399,color:#FFFFFF;

    class USER,CHAT,THREAD identity;

    class AGENT,STATE,SAVER agent;

    class METADATA,CHECKPOINTS,BLOBS,WRITES data;

    style DB fill:#102C2A,stroke:#34D399,color:#FFFFFF

    style MEMORY fill:#142D42,stroke:#2DD4BF,color:#FFFFFF
```

### Memory Capabilities

- Persistent conversation state.
- Context-aware responses.
- Independent conversation threads.
- Conversation restoration after browser refresh.
- User-specific checkpoint identifiers.
- Conversation ownership validation.
- Checkpoint cleanup during conversation deletion.
- Separation of conversation metadata and agent state.

### Example Conversation

| User Message                 | Context                                 |
| ---------------------------- | --------------------------------------- |
| My destination is Singapore. | Destination established                 |
| My budget is 50,000 INR.     | Budget established                      |
| I am traveling alone.        | Traveler preference established         |
| Create an itinerary for me.  | Agent uses earlier conversation context |

---

## 🔐 Authentication and Security

Authentication is implemented using Supabase Auth.

The frontend manages the authenticated user session,
while the backend validates bearer tokens before
accessing protected application resources.

### Authentication Flow

```mermaid
%%{init: {
    "theme": "base",
    "themeVariables": {
        "background": "#0B1628",
        "actorBkg": "#143D40",
        "actorBorder": "#2DD4BF",
        "actorTextColor": "#FFFFFF",
        "actorLineColor": "#7895B2",
        "signalColor": "#7895B2",
        "signalTextColor": "#60A5FA",
        "labelBoxBkgColor": "#30244D",
        "labelBoxBorderColor": "#A78BFA",
        "labelTextColor": "#FFFFFF",
        "noteBkgColor": "#40351D",
        "noteBorderColor": "#FBBF24",
        "noteTextColor": "#FFFFFF",
        "activationBkgColor": "#172F50",
        "activationBorderColor": "#60A5FA",
        "fontFamily": "Arial"
    }
}}%%

sequenceDiagram

    autonumber

    actor U as 🌍 User

    participant F as 🖥️ Frontend

    participant S as Supabase Auth

    participant A as ⚡ FastAPI

    participant D as 🐘 PostgreSQL

    rect rgba(13, 148, 136, 0.08)

        Note over U,S: Authentication Phase

        U->>F: Enter email and password

        F->>S: Sign-in request

        S-->>F: Authenticated session

    end

    rect rgba(96, 165, 250, 0.08)

        Note over F,A: Protected API Request

        F->>A: Request with bearer token

        A->>S: Validate access token

        S-->>A: User identity

    end

    rect rgba(52, 211, 153, 0.08)

        Note over A,D: Authorized Data Access

        A->>D: Synchronize user profile

        A->>D: Verify ownership and access records

        D-->>A: Authorized query result

        A-->>F: Validated API response

        F-->>U: Display requested information

    end
```

### Implemented Security Measures

| Security Area         | Implementation                                   |
| --------------------- | ------------------------------------------------ |
| Authentication        | Supabase Auth                                    |
| Session Management    | Supabase client session                          |
| API Protection        | Bearer token validation                          |
| User Authorization    | Conversation ownership checks                    |
| Data Isolation        | User-specific records and checkpoint identifiers |
| Database Queries      | SQLAlchemy and parameterized SQL                 |
| Credential Management | Environment variables                            |
| Markdown Security     | DOMPurify sanitization                           |
| Execution Control     | Agent timeout and recursion limit                |
| Error Handling        | Controlled API error responses                   |
| Transport Security    | HTTPS on Render                                  |

Sensitive credentials are excluded from version control.

---

## ⚡ Asynchronous Resource Management

TravelAssist AI manages shared application resources
through the FastAPI lifespan.

This avoids unnecessarily rebuilding the AI agent or
recreating authentication network clients for every
incoming request.

```mermaid
%%{init: {
    "theme": "base",
    "themeVariables": {
        "primaryTextColor": "#FFFFFF",
        "lineColor": "#7895B2",
        "fontFamily": "Arial"
    }
}}%%

flowchart TD

    START(["🚀 Application Startup"])

    HTTP["Initialize Shared HTTP Client"]

    POSTGRES["Connect PostgreSQL Checkpointer"]

    SETUP["Initialize Checkpoint Tables"]

    AGENT["Initialize LangChain Agent"]

    subgraph RUNTIME["⚡ APPLICATION RUNTIME"]
        direction LR

        API["FastAPI Requests"]

        AUTH["Reusable Auth Client"]

        AI["Reusable Agent"]

        POOL["SQLAlchemy Connection Pool"]

        MEMORY["Persistent Checkpointer"]

        API --> AUTH

        API --> AI

        API --> POOL

        AI <--> MEMORY
    end

    SHUTDOWN(["Application Shutdown"])

    RESET["Release Agent Reference"]

    CLOSE["Close Checkpoint and HTTP Connections"]

    DISPOSE["Dispose Database Connection Pool"]

    FINISH(["✅ Resource Cleanup Complete"])

    START --> HTTP

    HTTP --> POSTGRES

    POSTGRES --> SETUP

    SETUP --> AGENT

    AGENT --> API

    RUNTIME --> SHUTDOWN

    SHUTDOWN --> RESET

    RESET --> CLOSE

    CLOSE --> DISPOSE

    DISPOSE --> FINISH

    classDef lifecycle fill:#08786F,stroke:#5EEAD4,color:#FFFFFF;

    classDef resource fill:#172F50,stroke:#60A5FA,color:#FFFFFF;

    classDef memory fill:#123B35,stroke:#34D399,color:#FFFFFF;

    classDef ai fill:#30244D,stroke:#A78BFA,color:#FFFFFF;

    class START,SHUTDOWN,FINISH lifecycle;

    class HTTP,API,AUTH,RESET,CLOSE,DISPOSE resource;

    class POSTGRES,SETUP,POOL,MEMORY memory;

    class AGENT,AI ai;

    style RUNTIME fill:#102238,stroke:#60A5FA,color:#FFFFFF
```

### Resource Management Features

- Shared authentication HTTP client.
- HTTP connection reuse.
- Cached asynchronous SQLAlchemy engine.
- Database connection pooling.
- Reusable initialized LangChain agent.
- Application-scoped PostgreSQL checkpointer.
- Conditional user profile updates.
- Automatic transaction management.
- Graceful application resource cleanup.

---

## 💻 Technology Stack

<div align="center">

<img
  src="https://skillicons.dev/icons?i=python,fastapi,postgres,supabase,html,css,js,git,github&perline=9"
  alt="Technology Stack"
/>

</div>

<br>

| Category           | Technology              | Purpose                              |
| ------------------ | ----------------------- | ------------------------------------ |
| Language           | Python 3.11             | Backend development                  |
| AI Framework       | LangChain               | Agent orchestration and tool calling |
| State Management   | LangGraph               | Persistent agent state               |
| LLM Provider       | Groq                    | Language model inference             |
| LLM Model          | GPT-OSS 120B            | Reasoning and response generation    |
| Backend            | FastAPI                 | Asynchronous REST APIs               |
| ASGI Server        | Uvicorn                 | Application serving                  |
| Database           | PostgreSQL              | Persistent application storage       |
| Authentication     | Supabase Auth           | User identity management             |
| ORM                | SQLAlchemy Async        | Database operations                  |
| Database Driver    | Psycopg                 | PostgreSQL connectivity              |
| Migrations         | Alembic                 | Database schema management           |
| HTTP Client        | HTTPX                   | Asynchronous external requests       |
| Validation         | Pydantic                | Data validation and schemas          |
| Configuration      | Pydantic Settings       | Environment configuration            |
| Frontend           | HTML5, CSS3, JavaScript | Responsive interface                 |
| Markdown           | Marked.js               | Assistant response rendering         |
| Sanitization       | DOMPurify               | HTML sanitization                    |
| Testing            | Pytest, Pytest Asyncio  | Automated testing                    |
| Code Quality       | Ruff                    | Linting and formatting               |
| Package Management | UV                      | Dependency management                |
| Version Control    | Git, GitHub             | Source code management               |
| Deployment         | Render                  | Cloud application hosting            |

---

## 📁 Project Structure

```text
ai-travel-assistant/
│
├── app/
│   │
│   ├── agents/
│   │   ├── agent.py
│   │   ├── context.py
│   │   ├── llm.py
│   │   ├── prompts.py
│   │   └── tools.py
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   ├── core/
│   │   ├── auth.py
│   │   ├── config.py
│   │   └── exceptions.py
│   │
│   ├── database/
│   │   ├── base.py
│   │   ├── checkpointer.py
│   │   ├── connection.py
│   │   ├── models.py
│   │   └── seed.py
│   │
│   ├── schemas/
│   │   ├── chat.py
│   │   └── itinerary.py
│   │
│   ├── services/
│   │   ├── budget_service.py
│   │   ├── conversation_service.py
│   │   ├── currency_service.py
│   │   ├── destination_service.py
│   │   ├── itinerary_service.py
│   │   └── weather_service.py
│   │
│   ├── static/
│   │   ├── auth.html
│   │   ├── auth.css
│   │   ├── auth.js
│   │   ├── glass.css
│   │   ├── index.html
│   │   ├── script.js
│   │   ├── session.js
│   │   ├── style.css
│   │   └── theme.js
│   │
│   └── main.py
│
├── docs/
│   └── screenshots/
│       ├── light-mode.png
│       ├── dark-mode.png
│       ├── authentication.png
│       ├── ai-conversation.png
│       ├── conversation-history.png
│       └── mobile-view.png
│
├── migrations/
│   └── versions/
│
├── tests/
│
├── .env.example
├── .gitignore
├── .python-version
├── alembic.ini
├── pyproject.toml
├── uv.lock
├── render.yaml
└── README.md
```

### Module Responsibilities

| Module         | Responsibility                                         |
| -------------- | ------------------------------------------------------ |
| `app/agents`   | LLM configuration, prompts, tools and AI orchestration |
| `app/api`      | REST API endpoints                                     |
| `app/core`     | Authentication, configuration and exception handling   |
| `app/database` | Database models, connections and persistent memory     |
| `app/schemas`  | Request and response validation                        |
| `app/services` | Travel business logic                                  |
| `app/static`   | Authentication and chat frontend                       |
| `migrations`   | Database schema version control                        |
| `tests`        | Automated application tests                            |
| `docs`         | Project screenshots and documentation                  |
| `render.yaml`  | Cloud deployment configuration                         |

---

## 🚀 Getting Started

### Prerequisites

Before running the application locally, ensure that you have:

- Python 3.11.
- UV package manager.
- Git.
- A Groq account and API key.
- A Supabase project.
- PostgreSQL database access.

### 1. Clone the Repository

```bash
git clone https://github.com/Balajibalu7899/ai-travel-assistant.git

cd ai-travel-assistant
```

### 2. Install UV

If UV is not already installed, follow the official
installation guide:

https://docs.astral.sh/uv/getting-started/installation/

### 3. Install Project Dependencies

Install dependencies using the existing lock file:

```bash
uv sync --locked
```

Verify the Python runtime:

```bash
uv run python --version
```

### 4. Configure Environment Variables

Create a local environment file:

```bash
cp .env.example .env
```

Update the required environment variables:

```dotenv
GROQ_API_KEY=your_groq_api_key

DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST:5432/DATABASE

SUPABASE_URL=https://your-project-ref.supabase.co

SUPABASE_PUBLISHABLE_KEY=your_publishable_key
```

Use the Supabase PostgreSQL session pooler connection
string with the SQLAlchemy Psycopg dialect.

URL-encode special characters in database credentials
when constructing the connection URL.

> Never commit the actual `.env` file or expose private
> API keys and database credentials.

### 5. Configure Supabase

Create or configure a Supabase project.

- Enable email and password authentication.
- Obtain the Supabase project URL.
- Obtain the Supabase publishable key.
- Obtain the PostgreSQL session pooler connection string.
- Configure the authentication site URL.
- Configure the allowed authentication redirect URLs.

#### Local Development URLs

```text
http://127.0.0.1:8000

http://127.0.0.1:8000/auth
```

#### Production URLs

```text
https://travelassist-ai.onrender.com

https://travelassist-ai.onrender.com/auth
```

Configure the production application URL as the Site URL
when deploying the application and retain the required
local development redirect URLs.

### 6. Apply Database Migrations

```bash
uv run alembic upgrade head
```

Verify the current database revision:

```bash
uv run alembic current
```

Verify schema consistency:

```bash
uv run alembic check
```

The application initializes its LangGraph checkpoint
resources during startup.

### 7. Start the Application

```bash
uv run uvicorn app.main:app --reload --no-access-log
```

### 8. Access the Application

| Resource         | Local URL                    |
| ---------------- | ---------------------------- |
| Travel Assistant | http://127.0.0.1:8000        |
| Authentication   | http://127.0.0.1:8000/auth   |
| Swagger UI       | http://127.0.0.1:8000/docs   |
| ReDoc            | http://127.0.0.1:8000/redoc  |
| Health Check     | http://127.0.0.1:8000/health |

---

## ⚙️ Environment Variables

Application configuration is managed using
Pydantic Settings.

### Application Configuration

| Variable    | Description             | Example Default |
| ----------- | ----------------------- | --------------- |
| APP_NAME    | Application name        | TravelAssist AI |
| APP_VERSION | Application version     | 0.1.0           |
| APP_ENV     | Application environment | development     |
| APP_DEBUG   | Debug configuration     | false           |

### Groq Configuration

| Variable         | Description              | Example Default     |
| ---------------- | ------------------------ | ------------------- |
| GROQ_API_KEY     | Groq API credential      | Required            |
| GROQ_MODEL       | Language model           | openai/gpt-oss-120b |
| GROQ_TEMPERATURE | Model temperature        | 0.1                 |
| GROQ_MAX_TOKENS  | Maximum generated tokens | 2048                |
| GROQ_TIMEOUT     | Model request timeout    | 60                  |
| GROQ_MAX_RETRIES | Model request retries    | 2                   |

### Database Configuration

| Variable                 | Description                   | Example Default |
| ------------------------ | ----------------------------- | --------------- |
| DATABASE_URL             | PostgreSQL connection URL     | Required        |
| DATABASE_POOL_SIZE       | Database connection pool size | 3               |
| DATABASE_MAX_OVERFLOW    | Additional pool connections   | 2               |
| DATABASE_POOL_TIMEOUT    | Pool checkout timeout         | 30              |
| DATABASE_POOL_RECYCLE    | Connection recycling interval | 1800            |
| DATABASE_CONNECT_TIMEOUT | Database connection timeout   | 10              |

### Authentication Configuration

| Variable                 | Description              | Example Default |
| ------------------------ | ------------------------ | --------------- |
| SUPABASE_URL             | Supabase project URL     | Required        |
| SUPABASE_PUBLISHABLE_KEY | Supabase publishable key | Required        |

### Agent and HTTP Configuration

| Variable              | Description                     | Example Default |
| --------------------- | ------------------------------- | --------------- |
| HTTP_TIMEOUT          | External HTTP timeout           | 15              |
| AGENT_RECURSION_LIMIT | Agent execution recursion limit | 25              |

Refer to `.env.example` for the configuration template.

---

## 🔌 API Reference

TravelAssist AI exposes REST API endpoints through FastAPI.

### Interactive API Documentation

<div align="center">

[![Swagger UI](https://img.shields.io/badge/Swagger_UI-Live_API_Documentation-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)](https://travelassist-ai.onrender.com/docs)

[![ReDoc](https://img.shields.io/badge/ReDoc-API_Reference-E53935?style=for-the-badge)](https://travelassist-ai.onrender.com/redoc)

</div>

### API Base Path

```text
/api/v1
```

### Public Endpoints

| Method | Endpoint              | Description                         |
| ------ | --------------------- | ----------------------------------- |
| GET    | `/`                   | Serve chat interface                |
| GET    | `/auth`               | Serve authentication interface      |
| GET    | `/health`             | Application liveness check          |
| GET    | `/api/v1/auth/config` | Public authentication configuration |

### Protected Endpoints

| Method | Endpoint                            | Description                    |
| ------ | ----------------------------------- | ------------------------------ |
| POST   | `/api/v1/conversations`             | Create a conversation          |
| GET    | `/api/v1/conversations`             | List owned conversations       |
| GET    | `/api/v1/conversations/{thread_id}` | Retrieve conversation history  |
| PATCH  | `/api/v1/conversations/{thread_id}` | Rename conversation            |
| DELETE | `/api/v1/conversations/{thread_id}` | Delete conversation and memory |
| POST   | `/api/v1/chat`                      | Execute a travel query         |

Protected endpoints require an authenticated bearer token.

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Create Conversation

```http
POST /api/v1/conversations
```

Example response:

```json
{
  "thread_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### Send Travel Query

```http
POST /api/v1/chat
Content-Type: application/json
```

Example request:

```json
{
  "thread_id": "550e8400-e29b-41d4-a716-446655440000",
  "query": "Plan a three-day trip to Singapore."
}
```

Example response:

```json
{
  "thread_id": "550e8400-e29b-41d4-a716-446655440000",
  "answer": "Here is your personalized Singapore itinerary..."
}
```

### List Conversations

```http
GET /api/v1/conversations
```

Returns the authenticated user's conversation metadata,
including conversation identifiers, titles and timestamps.

### Retrieve Conversation History

```http
GET /api/v1/conversations/{thread_id}
```

Returns the requested conversation metadata and its
persisted user and assistant messages.

### Rename Conversation

```http
PATCH /api/v1/conversations/{thread_id}
Content-Type: application/json
```

Example request:

```json
{
  "title": "Singapore Vacation Plan"
}
```

### Delete Conversation

```http
DELETE /api/v1/conversations/{thread_id}
```

Successful response:

```text
204 No Content
```

Deleting a conversation removes its associated checkpoint
data without deleting independently stored itineraries.

### Error Handling

| Status Code | Description                                 |
| ----------- | ------------------------------------------- |
| 401         | Missing, invalid or expired authentication  |
| 404         | Conversation not found                      |
| 409         | User profile synchronization conflict       |
| 413         | AI token limit exceeded                     |
| 422         | Request validation or agent recursion limit |
| 429         | AI provider rate limit reached              |
| 502         | AI service failure                          |
| 503         | Authentication service unavailable          |
| 504         | Agent execution timeout                     |

Refer to the live Swagger documentation for the complete
request and response schemas.

---

## 💬 Example Prompts

### 📍 Destination Discovery

- Compare Dubai and Bangkok.
- Suggest destinations for a solo vacation.
- Recommend places to visit in Singapore.

### 🗺️ Travel Planning

- Plan a three-day Singapore trip.
- Create a family vacation itinerary.
- Suggest activities for a weekend getaway.
- Recommend heritage sites, beaches and nature attractions.

### 🌤️ Weather

- What is the weather in Singapore?
- Check the weather in Tokyo.
- Help me plan around the weather.

### 💱 Currency Conversion

- Convert 100 USD to INR.
- Convert 50,000 INR to SGD.
- How much is 500 EUR in INR?

### 💰 Travel Budget

- Calculate my travel budget.
- Estimate expenses for a five-day vacation.
- Help me plan an affordable trip.

### 💾 Itinerary Management

- Save my travel itinerary.
- Show my saved itineraries.
- Retrieve my previous travel plans.

### 🧠 Context-Aware Conversation

```text
User:
My destination is Singapore.

User:
My budget is 50,000 INR.

User:
I am traveling alone for three days.

User:
Create a personalized itinerary for me.
```

The agent can use information established in earlier
messages when generating a response within the same
conversation thread.

---

## 🧪 Testing and Code Quality

The project includes automated backend tests covering
application configuration, services, authentication,
database operations, agent behavior and API endpoints.

<div align="center">

![Pytest](https://img.shields.io/badge/Pytest-Automated_Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

![Ruff](https://img.shields.io/badge/Ruff-Linting_and_Formatting-FCC21B?style=for-the-badge&logo=ruff&logoColor=black)

</div>

### Run All Tests

```bash
uv run pytest
```

### Run Tests in Quiet Mode

```bash
uv run pytest -q
```

### Check Code Quality

```bash
uv run ruff check .
```

### Format Python Code

```bash
uv run ruff format .
```

### Verify Formatting Without Modifying Files

```bash
uv run ruff format --check .
```

### Verify Dependency Lock File

```bash
uv lock --check
```

### Verify Database Migrations

```bash
uv run alembic current

uv run alembic heads

uv run alembic check
```

### Verify JavaScript Syntax

If Node.js is installed:

```bash
node --check app/static/script.js

node --check app/static/auth.js

node --check app/static/theme.js

node --check app/static/session.js
```

### Functional Verification

| Area                    | Verification                                 |
| ----------------------- | -------------------------------------------- |
| Authentication          | Sign-in, registration and sign-out           |
| AI Agent                | Travel queries and dynamic tool calling      |
| Memory                  | Context preservation and history restoration |
| Conversation Management | Create, search, rename and delete            |
| Persistence             | Save and retrieve itinerary records          |
| Frontend                | Theme switching and responsive layout        |
| API                     | Request validation and authenticated access  |
| Database                | Schema consistency and migrations            |
| Deployment              | Application startup and health endpoint      |

---

## ☁️ Deployment

TravelAssist AI is deployed as a cloud-hosted FastAPI
web service on Render, serving both the backend APIs
and frontend application.

PostgreSQL, authentication and LLM inference are
provided through external hosted services.

### 🌐 Live Deployment

<div align="center">

[![Launch Application](https://img.shields.io/badge/Launch_Application-TravelAssist_AI-08786F?style=for-the-badge&logo=render&logoColor=white)](https://travelassist-ai.onrender.com)

</div>

| Resource          | URL                                                                        |
| ----------------- | -------------------------------------------------------------------------- |
| Live Application  | [TravelAssist AI](https://travelassist-ai.onrender.com)                    |
| Authentication    | [Sign In](https://travelassist-ai.onrender.com/auth)                       |
| API Documentation | [Swagger UI](https://travelassist-ai.onrender.com/docs)                    |
| API Reference     | [ReDoc](https://travelassist-ai.onrender.com/redoc)                        |
| Health Check      | [Application Health](https://travelassist-ai.onrender.com/health)          |
| Source Code       | [GitHub Repository](https://github.com/Balajibalu7899/ai-travel-assistant) |

### Deployment Architecture

```mermaid
%%{init: {
    "theme": "base",
    "themeVariables": {
        "primaryTextColor": "#FFFFFF",
        "lineColor": "#7895B2",
        "fontFamily": "Arial"
    },
    "flowchart": {
        "curve": "basis",
        "nodeSpacing": 45,
        "rankSpacing": 60
    }
}}%%

flowchart TD

    DEV["💻 Local Development"]

    GITHUB["GitHub Repository<br/>main branch"]

    BLUEPRINT["📄 Render Blueprint<br/>render.yaml"]

    USER(["🌍 Web Browser"])

    subgraph HOSTING["☁️ RENDER WEB SERVICE"]
        direction TB

        WEB["🖥️ Static Frontend<br/>HTML · CSS · JavaScript"]

        API["⚡ FastAPI + Uvicorn"]

        AGENT["🤖 LangChain Agent"]

        WEB <--> API

        API <--> AGENT
    end

    subgraph SUPABASE["SUPABASE CLOUD"]
        direction TB

        AUTH["🔐 Supabase Auth"]

        DB[("🐘 PostgreSQL")]

        MEMORY[("🧠 LangGraph Checkpoints")]

        DB --- MEMORY
    end

    subgraph AI["AI INFERENCE"]
        GROQ["🚀 Groq<br/>GPT-OSS 120B"]
    end

    subgraph TRAVEL["TRAVEL DATA SERVICES"]
        direction LR

        WEATHER["🌤️ Weather API"]

        CURRENCY["💱 Currency API"]
    end

    DEV -->|Git Push| GITHUB

    GITHUB --> BLUEPRINT

    BLUEPRINT -->|Build and Deploy| API

    USER -->|HTTPS| WEB

    WEB <-->|Authentication| AUTH

    API <-->|Token Validation| AUTH

    API <-->|Application Data| DB

    AGENT <-->|Conversation State| MEMORY

    AGENT <-->|LLM Inference| GROQ

    AGENT <-->|Tool Services| WEATHER

    AGENT <-->|Tool Services| CURRENCY

    classDef user fill:#08786F,stroke:#5EEAD4,color:#FFFFFF,stroke-width:2px;

    classDef hosting fill:#172F50,stroke:#60A5FA,color:#FFFFFF;

    classDef agent fill:#30244D,stroke:#A78BFA,color:#FFFFFF;

    classDef data fill:#123B35,stroke:#34D399,color:#FFFFFF;

    classDef inference fill:#472A22,stroke:#FB923C,color:#FFFFFF;

    classDef service fill:#40351D,stroke:#FBBF24,color:#FFFFFF;

    classDef source fill:#253041,stroke:#94A3B8,color:#FFFFFF;

    class USER user;

    class WEB,API hosting;

    class AGENT agent;

    class AUTH,DB,MEMORY data;

    class GROQ inference;

    class WEATHER,CURRENCY service;

    class DEV,GITHUB,BLUEPRINT source;

    style HOSTING fill:#102238,stroke:#60A5FA,color:#FFFFFF,stroke-width:2px

    style SUPABASE fill:#102C2A,stroke:#34D399,color:#FFFFFF,stroke-width:2px

    style AI fill:#30221F,stroke:#FB923C,color:#FFFFFF,stroke-width:2px

    style TRAVEL fill:#29251C,stroke:#FBBF24,color:#FFFFFF,stroke-width:2px
```

### Hosting Stack

<div align="center">

![Render](https://img.shields.io/badge/Render-Web_Service-000000?style=for-the-badge&logo=render&logoColor=white)

![Supabase](https://img.shields.io/badge/Supabase-Database_and_Auth-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white)

![Groq](https://img.shields.io/badge/Groq-AI_Inference-F55036?style=for-the-badge)

![GitHub](https://img.shields.io/badge/GitHub-Continuous_Deployment-181717?style=for-the-badge&logo=github&logoColor=white)

</div>

| Component                | Platform                          |
| ------------------------ | --------------------------------- |
| Backend Hosting          | Render                            |
| Frontend Hosting         | FastAPI static files on Render    |
| Database                 | Supabase PostgreSQL               |
| Authentication           | Supabase Auth                     |
| Persistent Memory        | LangGraph PostgreSQL checkpointer |
| LLM Inference            | Groq                              |
| Source Control           | GitHub                            |
| Deployment Configuration | Render Blueprint                  |
| Transport Security       | HTTPS                             |

### Deployment Configuration

The application uses a Render Blueprint configuration
maintained in the repository root:

```text
render.yaml
```

The Blueprint defines:

- Python runtime.
- Free web service instance.
- GitHub main branch.
- Dependency installation command.
- Uvicorn startup command.
- Application health endpoint.
- Environment variables.
- Private credential configuration.

### Build Command

```bash
uv sync --locked --no-dev
```

### Production Start Command

```bash
uv run --no-sync uvicorn app.main:app \
  --host 0.0.0.0 \
  --port $PORT \
  --workers 1 \
  --no-access-log
```

### Health Check

```text
/health
```

### Deploying Your Own Instance

1. Fork or clone the GitHub repository.
2. Create a Render account.
3. Connect your GitHub repository.
4. Create a Blueprint using `render.yaml`.
5. Configure the required environment variables.
6. Apply database migrations to your target database.
7. Deploy the application.
8. Configure Supabase authentication URLs.
9. Verify application startup and functionality.

### Required Production Credentials

The following values are configured privately
through the Render dashboard.

| Environment Variable     | Purpose                        |
| ------------------------ | ------------------------------ |
| GROQ_API_KEY             | LLM inference                  |
| DATABASE_URL             | PostgreSQL connectivity        |
| SUPABASE_URL             | Supabase project configuration |
| SUPABASE_PUBLISHABLE_KEY | Supabase authentication        |

Actual credential values are not stored in
`render.yaml` or the public GitHub repository.

### Continuous Deployment

Render is connected to the GitHub main branch.

The deployment workflow follows:

```text
Local Development
        |
        v
Git Commit and Push
        |
        v
GitHub Main Branch
        |
        v
Render Build and Deployment
        |
        v
Updated Public Application
```

### Free-Tier Hosting Notice

TravelAssist AI uses Render's free web service.

- Inactive instances may spin down.
- The first request after inactivity may take
  50 seconds or longer.
- LLM requests are subject to Groq usage limits.
- Database and authentication usage are subject
  to Supabase plan limits.
- External travel APIs may have availability
  and rate-limit restrictions.

The deployed application is intended for portfolio
demonstrations and educational use rather than
production-scale workloads.

---

## 🧩 Design Decisions

### 🤖 Agentic AI Instead of a Traditional Chatbot

LangChain tool calling enables the model to dynamically
select travel-related operations based on the user's
request.

The application can interact with external services
and persistent records instead of relying exclusively
on generated text.

### 🧠 Persistent Memory Instead of Temporary State

LangGraph checkpoints are stored in PostgreSQL, allowing
conversation context to survive browser refreshes and
application restarts.

### ⚡ Asynchronous Backend

FastAPI, HTTPX, SQLAlchemy and Psycopg provide asynchronous
operations for database access and external API requests.

### 🧱 Modular Service Layer

Travel-related operations are separated into dedicated
services, improving maintainability, readability
and testability.

### 🔐 User-Isolated Conversations

Authenticated user identities and conversation ownership
checks restrict access to user-specific application data.

### ♻️ Shared Application Resources

The authentication HTTP client, database engine, LangChain
agent and PostgreSQL checkpointer are reused instead of
being initialized for each request.

### 🎨 Lightweight Frontend

The frontend uses vanilla JavaScript, HTML and CSS,
avoiding a separate frontend framework and build pipeline.

### 📦 Reproducible Dependencies

UV and the committed dependency lock file provide a
consistent dependency installation workflow.

### 🗄️ Database Schema Management

Alembic manages application database schema changes,
while LangGraph initializes and manages its checkpoint
storage.

### ☁️ Lightweight Cloud Deployment

The frontend and backend are hosted together as one
FastAPI web service, avoiding separate frontend hosting
and unnecessary infrastructure components.

Supabase provides persistent data storage and authentication,
while Groq provides externally hosted LLM inference.

---

## ⚠️ Limitations

TravelAssist AI is designed as a practical full-stack
AI portfolio project.

Current limitations include:

- AI-generated travel recommendations may be inaccurate.
- Weather and currency data depend on external providers.
- Free-tier LLM usage is subject to provider limits.
- Long conversations may exceed available model context.
- Complex agent requests may encounter execution timeouts.
- Remote database latency can affect conversation loading.
- Conversation title search operates on loaded history.
- AI responses are returned after agent execution completes.
- Free cloud instances may experience cold-start delays.
- Registration and email delivery depend on Supabase
  authentication configuration and service limits.
- Travel prices and availability should be verified
  independently.
- The application does not directly book flights or hotels.

---

## 🔮 Future Enhancements

Potential future improvements include:

- Streaming AI responses.
- Long-conversation context optimization.
- Downloadable travel itineraries.
- Interactive destination maps.
- Travel preference personalization.
- Additional travel information integrations.
- Multilingual travel assistance.
- Expanded automated frontend testing.
- Enhanced request cancellation and recovery.
- Application-level request quotas and rate limiting.

These enhancements are optional and are not required
for the existing application workflow.

---

## 🎯 Engineering Highlights

TravelAssist AI demonstrates practical experience in
building and deploying an end-to-end AI-powered application.

<div align="center">

<table>
  <tr>
    <td align="center" width="33%">
      <h2>🤖</h2>
      <strong>Generative AI</strong>
      <br><br>
      LLM integration, 12 custom tools
      and agent orchestration
    </td>
    <td align="center" width="33%">
      <h2>⚙️</h2>
      <strong>Backend Engineering</strong>
      <br><br>
      Asynchronous Python,
      REST APIs and service architecture
    </td>
    <td align="center" width="33%">
      <h2>🐘</h2>
      <strong>Database Engineering</strong>
      <br><br>
      PostgreSQL, SQLAlchemy,
      migrations and persistent memory
    </td>
  </tr>
  <tr>
    <td align="center">
      <h2>🔐</h2>
      <strong>Authentication</strong>
      <br><br>
      Session validation and
      user-specific authorization
    </td>
    <td align="center">
      <h2>🎨</h2>
      <strong>Frontend Development</strong>
      <br><br>
      Responsive design,
      animations and interactive UI
    </td>
    <td align="center">
      <h2>🧪</h2>
      <strong>Software Engineering</strong>
      <br><br>
      Automated testing, code quality
      and dependency management
    </td>
  </tr>
  <tr>
    <td align="center">
      <h2>☁️</h2>
      <strong>Cloud Deployment</strong>
      <br><br>
      Render hosting, Blueprints
      and public HTTPS endpoints
    </td>
    <td align="center">
      <h2>🔄</h2>
      <strong>Continuous Deployment</strong>
      <br><br>
      GitHub-based builds
      and automated deployments
    </td>
    <td align="center">
      <h2>🧠</h2>
      <strong>Persistent AI Memory</strong>
      <br><br>
      LangGraph state management
      and user-scoped checkpoints
    </td>
  </tr>
</table>

</div>

---

## 📚 Technology References

- [Python](https://www.python.org/)
- [LangChain](https://docs.langchain.com/)
- [LangGraph](https://docs.langchain.com/)
- [Groq](https://groq.com/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [PostgreSQL](https://www.postgresql.org/)
- [Supabase](https://supabase.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [Alembic](https://alembic.sqlalchemy.org/)
- [Psycopg](https://www.psycopg.org/)
- [HTTPX](https://www.python-httpx.org/)
- [Pydantic](https://docs.pydantic.dev/)
- [Pytest](https://docs.pytest.org/)
- [Ruff](https://docs.astral.sh/ruff/)
- [UV](https://docs.astral.sh/uv/)
- [Render](https://render.com/)
- [Mermaid](https://mermaid.js.org/)

---

## 📄 License

This project is developed as a personal software
engineering and agentic AI portfolio project.

License information will be added when the repository's
distribution terms are finalized.

---

## 👨‍💻 Author

<div align="center">

### Balaji

**Full-Stack Agentic AI Application — TravelAssist AI**

Built with Python, LangChain, LangGraph, Groq,
FastAPI, PostgreSQL and modern web technologies.

<br>

[![GitHub](https://img.shields.io/badge/GitHub-Balajibalu7899-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Balajibalu7899)

[![Live Project](https://img.shields.io/badge/Live_Project-TravelAssist_AI-08786F?style=for-the-badge&logo=render&logoColor=white)](https://travelassist-ai.onrender.com)

<br>

**Travel smarter. Explore further.**

<br>

If you find this project useful or interesting,
consider giving the repository a star.

</div>

<!-- ====================================================== -->
<!--                         FOOTER                         -->
<!-- ====================================================== -->

<div align="center">

<img
  src="https://capsule-render.vercel.app/api?type=waving&color=0:0B172C,50:08786F,100:0D9488&height=120&section=footer"
  alt="TravelAssist AI Footer"
  width="100%"
/>

</div>
