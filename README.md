# Render Test API

This is a simple FastAPI application configured for quick deployment to Render.

## Local Development

1. Create a Python virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the development server:
   ```bash
   uvicorn main:app --reload
   ```

4. Open your browser and navigate to:
   - Root API: [http://127.0.0.1:8000/](http://127.0.0.1:8000/) (returns `{"message": "Hello"}`)
   - API Docs (Swagger UI): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   - Health Check: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

## Render Deployment Settings

When creating a new **Web Service** on Render, connect your Git repository and set the following options:

- **Runtime**: `Python`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
