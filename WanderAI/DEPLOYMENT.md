# Deployment Guide

This guide covers how to deploy the WanderAI application using Docker (recommended) or individually on cloud platforms.

## 🐳 Docker Deployment (Recommended)

The easiest way to run WanderAI is using Docker Compose. This will start both the frontend and backend services with a single command.

### Prerequisites
*   [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
*   An OpenAI API Key.

### Steps

1.  **Configure Environment**:
    Ensure your `backend/.env` file contains your OpenAI API key:
    ```env
    OPENAI_API_KEY=sk-your-api-key-here
    ```

2.  **Run with Docker Compose**:
    From the root of the project (where `docker-compose.yml` is located), run:

    ```bash
    docker-compose up --build
    ```

3.  **Access the App**:
    *   **Frontend**: Open [http://localhost:3000](http://localhost:3000).
    *   **Backend API**: Running at [http://localhost:8000](http://localhost:8000).

To stop the application, press `Ctrl+C` or run:
```bash
docker-compose down
```

---

## ☁️ Cloud Deployment

You can also deploy the frontend and backend separately to cloud providers.

### Backend (FastAPI)
Suitable providers: **Render**, **Railway**, **Fly.io**, **Heroku**.

**Example: Deploying to Render**
1.  Connect your repository to Render.
2.  Select "Web Service" and point to the `backend` directory.
3.  **Runtime**: Python 3.
4.  **Build Command**: `pip install -r requirements.txt`.
5.  **Start Command**: `uvicorn main:app --host 0.0.0.0 --port 10000`.
6.  **Environment Variables**:
    *   `OPENAI_API_KEY`: Your OpenAI API Key.
    *   `PYTHON_VERSION`: `3.10.0` (or compatible).

### Frontend (Next.js)
Suitable providers: **Vercel** (recommended), **Netlify**.

**Example: Deploying to Vercel**
1.  Push your code to a Git repository (GitHub/GitLab/Bitbucket).
2.  Import the project into Vercel.
3.  Select the `frontend` directory as the "Root Directory".
4.  Vercel will automatically detect Next.js.
5.  **Environment Variables**:
    *   `NEXT_PUBLIC_API_URL`: The URL of your deployed backend (e.g., `https://wanderai-backend.onrender.com`).
6.  Click **Deploy**.

## ⚠️ Important Notes

*   **CORS**: If deploying separately, ensure you update the `backend/main.py` CORS settings to allow requests from your deployed frontend domain.
*   **API URL**: The frontend needs to know where the backend is. Locally, this is `http://localhost:8000`. In production, you must set the `NEXT_PUBLIC_API_URL` environment variable for the frontend build.
