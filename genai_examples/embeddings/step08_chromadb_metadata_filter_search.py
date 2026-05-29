import chromadb

client = chromadb.Client()

collection = client.create_collection(
    name="support_tickets_metadata"
)

documents = [
    "Payment failed during checkout",
    "Order shipped yesterday",
    "User cannot login to account",
    "Refund has been processed",
    "Product price is too high",
    "Inventory stock is low"
]

ids = [
    "1",
    "2",
    "3",
    "4",
    "5",
    "6"
]

metadata = [
    {"category": "payment"},
    {"category": "shipping"},
    {"category": "account"},
    {"category": "refund"},
    {"category": "catalog"},
    {"category": "inventory"}
]

collection.add(
    documents=documents,
    ids=ids,
    metadatas=metadata
)


query = input("Enter your query?")

search_results = collection.query(
    query_texts=[query],
    n_results=1,
    where={"category":"payment"}
)

print(search_results["documents"][0])

print(search_results["metadatas"][0])