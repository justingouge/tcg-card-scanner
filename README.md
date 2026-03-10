# Run backend
cd backend
source venv/bin/activate
uvicorn app:app --reload

# Run frontend
cd frontend
npm start