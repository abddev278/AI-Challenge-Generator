# AI Challenge Generator – Full-Stack Application

A full-stack web application that generates AI-powered challenges and quizzes.  
The backend is built with **Python**, providing API routes, database access, and AI generation logic.  
The frontend is built with **React** and **Vite**, handling authentication, user interaction, and UI rendering.

This project demonstrates real-world full-stack concerns including API design, authentication, persistence, and AI integration.

---

## Tech Stack

### Backend
- Python 3
- FastAPI-style API architecture
- SQLite database
- Custom AI generation logic
- Environment-based configuration

### Frontend
- React
- Vite
- JavaScript (ES6+)
- Clerk authentication
- Modular component-based UI

---

## Project Structure

Backend/
│
├── src/
│ ├── database/
│ │ ├── db.py
│ │ └── models.py
│ │
│ ├── routes/
│ │ ├── init.py
│ │ ├── challenge.py
│ │ └── webhooks.py
│ │
│ ├── ai_generator.py
│ ├── utils.py
│ ├── server.py
│ ├── database.db
│ ├── .env
│ └── init.py
│
├── pyproject.toml
├── uv.lock
├── .python-version
└── .gitignore

Frontend/
│
├── public/
│
├── src/
│ ├── auth/
│ │ ├── AuthenticationPage.jsx
│ │ └── ClerkProviderWithRoutes.jsx
│ │
│ ├── challenge/
│ │ ├── ChallengeGenerator.jsx
│ │ └── MCQChallenge.jsx
│ │
│ ├── history/
│ │ └── HistoryPanel.jsx
│ │
│ ├── layout/
│ │ └── Layout.jsx
│ │
│ ├── utils/
│ │ └── api.js
│ │
│ ├── app.jsx
│ ├── main.jsx
│ ├── app.css
│ └── index.css
│
├── index.html
├── package.json
├── package-lock.json
├── vite-config.js
├── eslint.config.js
├── .env
└── .gitignore


---

## Backend Overview

The backend is responsible for:
- Serving API endpoints
- Generating AI-powered challenges
- Persisting data in a SQLite database
- Handling webhook events
- Encapsulating business logic

### Key Files

#### `server.py`
Entry point of the backend application.  
Initializes the API server, registers routes, and configures middleware.

#### `ai_generator.py`
Contains the logic for generating challenges using an AI or LLM.  
This module isolates AI concerns so the provider can be swapped without affecting API routes.

#### `utils.py`
Shared utility functions used across routes and services (validation, formatting, helpers).

---

### Database Layer (`database/`)

#### `db.py`
- Database connection setup
- Session management
- SQLite configuration

#### `models.py`
- Database models
- Schema definitions for stored challenges, attempts, or user history

---

### Routes (`routes/`)

#### `challenge.py`
Handles challenge-related endpoints:
- Generate new challenges
- Fetch existing challenges
- Store challenge results

#### `webhooks.py`
Receives and processes webhook events (e.g., authentication provider events such as Clerk).

---

## Frontend Overview

The frontend is a single-page application that:
- Manages user authentication
- Interacts with backend APIs
- Renders AI-generated challenges
- Displays user history

---

### Authentication (`auth/`)

- **ClerkProviderWithRoutes.jsx**  
  Wraps the application with Clerk authentication and route protection.

- **AuthenticationPage.jsx**  
  Handles sign-in and sign-up UI.

---

### Challenge Flow (`challenge/`)

- **ChallengeGenerator.jsx**  
  Sends requests to the backend to generate new AI challenges.

- **MCQChallenge.jsx**  
  Renders multiple-choice questions and handles user interaction.

---

### History (`history/`)

- **HistoryPanel.jsx**  
  Displays previously generated challenges and user results.

---

### Layout (`layout/`)

- **Layout.jsx**  
  Shared layout component used across pages (navigation, structure).

---

### API Layer (`utils/`)

- **api.js**  
  Centralized API client for communicating with the backend.  
  Handles HTTP requests, headers, and error handling.

---

## Environment Variables

### Backend (`Backend/src/.env`)

```env
DATABASE_URL=sqlite:///database.db
AI_API_KEY=your_api_key_here


