# PostgreSQL Connection Tester

This project is a simple Python script to test the connection to a PostgreSQL database. It uses `psycopg2` to establish the connection and `python-dotenv` to manage configuration via environment variables.

## Prerequisites

- Python 3.x
- PostgreSQL database

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Install dependencies**:
    It is recommended to use a virtual environment.
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

1.  **Create a `.env` file**:
    Copy the provided example file `.env.example` to a new file named `.env`.
    ```bash
    cp .env.example .env
    ```

2.  **Update credentials**:
    Open the `.env` file and update the variables with your PostgreSQL database credentials.

    ```dotenv
    DB_NAME=your_database_name
    DB_USER=your_username
    DB_HOST=localhost
    DB_PASSWORD=your_password
    DB_PORT=5432
    ```

## Usage

Run the script using Python:

```bash
python main.py
```

- If the connection is successful, it will print: `Connection to 'your_database_name' at 'localhost' successful!`
- If the connection fails, it will print an error message describing the issue.

## Project Structure

- `main.py`: The main script that attempts to connect to the database.
- `requirements.txt`: List of Python dependencies.
- `.env.example`: Template for the environment variables file.
- `README.md`: This documentation file.
