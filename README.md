# Student Management API

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd student-management-api
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on the `.env.example` file and set the required environment variables.

5. Run the application:
   ```bash
   uvicorn src.main:app --host 0.0.0.0 --port 8000
   ```

## Environment Variables
- `DATABASE_URL`: The URL for the PostgreSQL database.
- `SECRET_KEY`: A secret key for JWT authentication.