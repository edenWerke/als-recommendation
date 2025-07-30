# import requests
# import pandas as pd
# import scipy.sparse
# from implicit.als import AlternatingLeastSquares
# import pickle
# import os

# # Fetch order data from the API
# response = requests.get("http://147.93.94.157:3000/api/v1/orders")
# orders = response.json()['data']

# # Prepare user-item interaction data
# rows = []
# for order in orders:
#     user_id = order['userId']
#     for product in order['products']:
#         product_id = product['productId']
#         quantity = product.get('quantity', 1)
#         rows.append({'user_id': user_id, 'item_id': product_id, 'count': quantity})

# df = pd.DataFrame(rows)

# # Encode user and item IDs as integer indices
# user_map = {u: i for i, u in enumerate(df['user_id'].unique())}
# item_map = {i: j for j, i in enumerate(df['item_id'].unique())}
# df['user_idx'] = df['user_id'].map(user_map)
# df['item_idx'] = df['item_id'].map(item_map)

# # Build sparse matrix for ALS
# user_item_matrix = scipy.sparse.coo_matrix(
#     (df['count'], (df['user_idx'], df['item_idx']))
# ).tocsr()

# # Train ALS model
# model = AlternatingLeastSquares(factors=50, regularization=0.01, iterations=15)
# model.fit(user_item_matrix)

# # Save model and mappings
# MODEL_PATH = os.path.join(os.path.dirname(__file__), "app", "model.pkl")
# with open(MODEL_PATH, 'wb') as f:
#     pickle.dump({
#         'model': model,
#         'user_map': user_map,
#         'item_map': item_map,
#         'item_map_inv': {v: k for k, v in item_map.items()},
#         'user_item_matrix': user_item_matrix
#     }, f)

# print("ALS model trained and saved to app/model.pkl")
import requests
import pandas as pd
import scipy.sparse
from implicit.als import AlternatingLeastSquares
import pickle
import os

# Fetch order data from the API
response = requests.get("http://147.93.94.157:3000/api/v1/orders")
orders = response.json()['data']

# Prepare user-item interaction data
rows = []
for order in orders:
    user_id = order['userId']
    for product in order['products']:
        product_id = product['productId']
        quantity = product.get('quantity', 1)
        rows.append({'user_id': user_id, 'item_id': product_id, 'count': quantity})

df = pd.DataFrame(rows)

# Encode user and item IDs as integer indices
user_map = {u: i for i, u in enumerate(df['user_id'].unique())}
item_map = {i: j for j, i in enumerate(df['item_id'].unique())}
df['user_idx'] = df['user_id'].map(user_map)
df['item_idx'] = df['item_id'].map(item_map)

# Build sparse matrix for ALS
user_item_matrix = scipy.sparse.coo_matrix(
    (df['count'], (df['user_idx'], df['item_idx']))
).tocsr()

# Train ALS model
model = AlternatingLeastSquares(factors=50, regularization=0.01, iterations=15)
model.fit(user_item_matrix)

# Save model and mappings
MODEL_PATH = os.path.join(os.path.dirname(__file__), "app", "model.pkl")
with open(MODEL_PATH, 'wb') as f:
    pickle.dump({
        'model': model,
        'user_map': user_map,
        'item_map': item_map,
        'item_map_inv': {v: k for k, v in item_map.items()},
        'user_item_matrix': user_item_matrix
    }, f)

print("ALS model trained and saved to app/model.pkl")