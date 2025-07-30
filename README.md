# ALS Recommendation System Backend

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Train the ALS model:
   ```
   python save_model.py
   ```

3. Start the FastAPI server:
   ```
   uvicorn app.main:app --reload
   ```

## Endpoints

- `/recommendations/{user_id}` — Get product recommendations for a user.