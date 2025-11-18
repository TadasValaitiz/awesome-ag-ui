"""Main entry point for the backend application."""

from api.main import app
import uvicorn


def main():
    """Run the FastAPI application."""
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()
