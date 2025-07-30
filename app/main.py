# from fastapi import FastAPI, HTTPException
# from app.recommend import recommend_products, load_recommender, get_valid_product_ids

# app = FastAPI()

# @app.get("/")
# def read_root():
#     return {"message": "ALS Recommendation API is running"}

# @app.get("/recommendations/{user_id}")
# def get_recommendations(user_id: str):
#     recs = recommend_products(user_id)
#     if not recs:
#         raise HTTPException(status_code=404, detail="User not found or no recommendations available.")
#     return {"user_id": user_id, "recommendations": recs}

# @app.get("/users")
# def get_users():
#     data = load_recommender()
#     user_map = data['user_map']
#     return {"user_ids": list(user_map.keys())}

# # New endpoint for valid product IDs
# @app.get("/valid_products")
# def get_valid_products():
#     valid_product_ids = list(get_valid_product_ids())
#     return {"valid_product_ids": valid_product_ids}
from fastapi import FastAPI, HTTPException
from app.recommend import recommend_products, load_recommender, get_valid_product_ids, get_popular_products

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "ALS Recommendation API is running"}

@app.get("/recommendations/{user_id}")
def get_recommendations(user_id: str):
    recs = recommend_products(user_id)
    if not recs:
        raise HTTPException(status_code=404, detail="User not found or no recommendations available.")
    return {"user_id": user_id, "recommendations": recs}

@app.get("/users")
def get_users():
    data = load_recommender()
    user_map = data['user_map']
    return {"user_ids": list(user_map.keys())}

# @app.get("/recommendations/{user_id}")
# def get_recommendations(user_id: str):
#     data = load_recommender()
#     user_map = data['user_map']
#     if user_id not in user_map:
#         raise HTTPException(status_code=404, detail="User not found.")
#     recs = recommend_products(user_id)
#     if not recs:
#         raise HTTPException(status_code=404, detail="No recommendations available.")
#     return {"user_id": user_id, "recommendations": recs}

# New endpoint for valid product IDs
@app.get("/recommendations/{user_id}")
def get_recommendations(user_id: str):
    data = load_recommender()
    user_map = data['user_map']
    if user_id not in user_map:
        # Cold start: recommend popular products for new users
        recs = get_popular_products(5)
        return {
            "user_id": user_id,
            "recommendations": recs,
            "note": "User not found. Showing popular products."
        }
    recs = recommend_products(user_id)
    if not recs:
        # Existing user but no recommendations, also show popular products
        recs = get_popular_products(5)
        return {
            "user_id": user_id,
            "recommendations": recs,
            "note": "No recommendations available for this user. Showing popular products."
        }
    return {"user_id": user_id, "recommendations": recs}
@app.get("/valid_products")
def get_valid_products():
    valid_product_ids = list(get_valid_product_ids())
    return {"valid_product_ids": valid_product_ids}

# New endpoint for popular products
@app.get("/popular_products")
def popular_products(n: int = 5):
    return {"popular_product_ids": get_popular_products(n)}