# import pickle
# import os
# import numpy as np
# import requests

# MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
# ORDERS_API_URL = "http://147.93.94.157:3000/api/v1/orders"

# def load_recommender():
#     with open(MODEL_PATH, "rb") as f:
#         data = pickle.load(f)
#     return data

# def get_valid_product_ids():
#     response = requests.get(ORDERS_API_URL)
#     orders = response.json().get('data', [])
#     valid_product_ids = set()
#     for order in orders:
#         for product in order.get('products', []):
#             valid_product_ids.add(product['productId'])
#     return valid_product_ids

# def recommend_products(user_id, n=5):
#     data = load_recommender()
#     model = data['model']
#     user_map = data['user_map']
#     item_map_inv = data['item_map_inv']
#     user_item_matrix = data['user_item_matrix']

#     if user_id not in user_map:
#         return []

#     valid_product_ids = get_valid_product_ids()

#     user_idx = user_map[user_id]
#     user_items = user_item_matrix[user_idx]
#     recs = model.recommend(user_idx, user_items, n * 2)  # get more to allow for filtering
#     result = []
#     for item in recs:
#         idx = int(item[0]) if isinstance(item, (list, tuple, np.ndarray)) else int(item)
#         product_id = item_map_inv[idx]
#         if product_id in valid_product_ids:
#             result.append(product_id)
#         if len(result) == n:
#             break
#     return result
# import pickle
# import os
# import numpy as np
# import requests

# MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
# ORDERS_API_URL = "http://147.93.94.157:3000/api/v1/orders"

# def load_recommender():
#     with open(MODEL_PATH, "rb") as f:
#         data = pickle.load(f)
#     return data

# def get_valid_product_ids():
#     response = requests.get(ORDERS_API_URL)
#     orders = response.json().get('data', [])
#     valid_product_ids = set()
#     for order in orders:
#         for product in order.get('products', []):
#             valid_product_ids.add(product['productId'])
#     return valid_product_ids

# def recommend_products(user_id, n=5):
#     data = load_recommender()
#     model = data['model']
#     user_map = data['user_map']
#     item_map_inv = data['item_map_inv']
#     user_item_matrix = data['user_item_matrix']

#     if user_id not in user_map:
#         return []

#     valid_product_ids = get_valid_product_ids()

#     user_idx = user_map[user_id]
#     user_items = user_item_matrix[user_idx]
#     recs = model.recommend(user_idx, user_items, n * 2)  # get more to allow for filtering
#     result = []
#     for item in recs:
#         idx = int(item[0]) if isinstance(item, (list, tuple, np.ndarray)) else int(item)
#         if idx in item_map_inv:
#             product_id = item_map_inv[idx]
#             if product_id in valid_product_ids:
#                 result.append(product_id)
#             if len(result) == n:
#                 break
#         # else: skip this idx
#     return result
import pickle
import os
import numpy as np
import requests

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")
ORDERS_API_URL = "http://147.93.94.157:3000/api/v1/orders"

def load_recommender():
    with open(MODEL_PATH, "rb") as f:
        data = pickle.load(f)
    return data

def get_valid_product_ids():
    response = requests.get(ORDERS_API_URL)
    orders = response.json().get('data', [])
    valid_product_ids = set()
    for order in orders:
        for product in order.get('products', []):
            valid_product_ids.add(product['productId'])
    return valid_product_ids

def get_popular_products(n=5):
    response = requests.get(ORDERS_API_URL)
    orders = response.json().get('data', [])
    product_counts = {}
    for order in orders:
        for product in order.get('products', []):
            pid = product['productId']
            product_counts[pid] = product_counts.get(pid, 0) + product.get('quantity', 1)
    # Sort by count, descending
    popular = sorted(product_counts, key=product_counts.get, reverse=True)
    return popular[:n]

def recommend_products(user_id, n=5):
    data = load_recommender()
    model = data['model']
    user_map = data['user_map']
    item_map_inv = data['item_map_inv']
    user_item_matrix = data['user_item_matrix']

    if user_id not in user_map:
        # Cold start: recommend popular products
        return get_popular_products(n)

    valid_product_ids = get_valid_product_ids()

    user_idx = user_map[user_id]
    user_items = user_item_matrix[user_idx]
    recs = model.recommend(user_idx, user_items, n * 2)  # get more to allow for filtering
    result = []
    for item in recs:
        idx = int(item[0]) if isinstance(item, (list, tuple, np.ndarray)) else int(item)
        if idx in item_map_inv:
            product_id = item_map_inv[idx]
            if product_id in valid_product_ids:
                result.append(product_id)
            if len(result) == n:
                break
    return result