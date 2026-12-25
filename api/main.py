# api/main.py: the backend of the app


from fastapi import FastAPI # Bring in the FastAPI class from the fastapi library
from fastapi.staticfiles import StaticFiles # a tool that hands out files like html, css, and js
from pathlib import Path # Path helps build file locations that work on any computer

# the web folder, where __file__ is this file (main.py)
# and .parent.parent goes up from api/ to the project folder
WEB = Path(__file__).resolve().parent.parent / "web"

# Create the application. "app" is the name uvicorn looks for
app = FastAPI()

# A "route": when a GET request (like opening a page) arrives
# at /api/health, run the function directly below
@app.get("/api/health")
def health():
    # Send back a small message. FastAPI turns it into JSON,
	# which is the standard text format for passing data on the web
	return {"status": "ok"}

# serve the files in web/ at the home address "/".
# html=True means "/" shows index.html
# Stays at the bottom of file so it doesn't catch /api requests first
app.mount("/", StaticFiles(directory=WEB, html=True))
