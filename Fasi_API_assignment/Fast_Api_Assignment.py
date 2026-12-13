"""
Basic FastAPI Reading Notes:
- FastAPI turns Python functions into web API endpoints.
- Returning a Python dict automatically sends JSON to the browser.
- Run with: uvicorn main:app --reload
- Interactive docs: http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI

# Create the FastAPI application instance that Uvicorn runs
app = FastAPI(
    title="My Basic FastAPI App",
    description="First FastAPI assignment with root and parameterized endpoints."
)


# @app.get("/") maps HTTP GET requests at the root URL to this function
@app.get("/")
def read_root():
    """
    Root endpoint (GET /):
    Acts like the home address of the API and returns a simple JSON welcome message.
    """
    return {"message": "Welcome to my FastAPI app"}


# Path parameter example: {name} in the URL is passed directly into the function argument
@app.get("/greet/{name}")
def greet_user(name: str):
    """
    Parameterized endpoint (GET /greet/{name}):
    - Path parameter: value is part of the URL path (e.g., /greet/Alex).
    - FastAPI validates that 'name' is a string and shows this note in /docs.
    """
    return {"greeting": f"Hello, {name}!"}
