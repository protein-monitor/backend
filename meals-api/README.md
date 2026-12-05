API service for managing meals.

## Run locally

Python version: 3.12

Create the virtual environment:

    python3.12 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Commands:

- `make run`: start the server on http://localhost:8000
- `make test`: run the tests
- `make lint`: check (and fix) the code style
- `make db-init`: create the 2 databases 'users and meals
