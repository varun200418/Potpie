For Live link of the app deployment use this -> https://potpie-qyyf85wb2-d-varuns-projects.vercel.app/


# WanderAI - AI Travel Itinerary Planner

WanderAI is an intelligent travel agent application that generates personalized travel itineraries based on your preferences, budget, and destination.

## Tech Stack

### Frontend
*   **Framework**: [Next.js](https://nextjs.org/) (React)
*   **Language**: TypeScript
*   **Styling**: [Tailwind CSS](https://tailwindcss.com/)
*   **Tools**: ESLint

### Backend
*   **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python)
*   **AI Agent**: [Pydantic-AI](https://ai.pydantic.dev/)
*   **Server**: Uvicorn

## Prerequisites

Before running the project, ensure you have the following installed:
*   [Node.js](https://nodejs.org/) (v18 or later recommended)
*   [Python](https://www.python.org/) (v3.10 or later)
*   An [OpenAI API Key](https://platform.openai.com/)

## Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Potpie/WanderAI
```

### 2. Backend Setup

Navigate to the backend directory and set up the Python environment.

```bash
cd backend
```

Create a virtual environment:

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

**Environment Configuration**:
Create a `.env` file in the `backend` directory (or ensure one exists) and add your OpenAI API Key:

```env
OPENAI_API_KEY=sk-your-api-key-here
```
*(Note: There is an existing `.env` file in the directory, make sure it is configured correctly).*

Run the backend server:

```bash
uvicorn main:app --reload
```
The backend API will be available at `http://127.0.0.1:8000`. API docs are at `http://127.0.0.1:8000/docs`.

### 3. Frontend Setup

Open a new terminal and navigate to the frontend directory.

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run the development server:

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

## Usage

1.  Ensure both the Backend (`uvicorn`) and Frontend (`npm run dev`) servers are running.
2.  Go to `http://localhost:3000`.
3.  Enter your destination, duration, interests, and budget.
4.  Click "Plan Trip" to generate your AI-curated itinerary.

