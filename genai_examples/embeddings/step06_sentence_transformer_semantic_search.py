from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Payment failed during checkout",
    "Order shipped yesterday",
    "User cannot login to account",
    "Refund has been processed",
    "Product price is too high",
    "Inventory stock is low"
]

query = input("Enter your query")

documents_embedding = model.encode(documents)

query_embedding = model.encode([query])

similarity = cosine_similarity(query_embedding,documents_embedding)

print(documents[similarity.argmax()])