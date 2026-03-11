# TCG Card Scanner

A machine learning-powered application for scanning and identifying trading cards.

## Setup

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm start
```

## Testing

The project includes a comprehensive testing suite for the backend API.

### Running Tests
```bash
cd backend
python run_tests.py
```

### Test Coverage
```bash
cd backend
pytest --cov --cov-report=html
```

See `backend/TESTING.md` for detailed testing documentation.

## Project Structure

- `backend/` - FastAPI backend with ML services
- `frontend/` - React frontend application
- `ml/` - Machine learning models and training scripts
- `datasets/` - Training data and card images