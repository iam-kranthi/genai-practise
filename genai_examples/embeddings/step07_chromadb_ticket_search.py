import chromadb

# database connection
chromadb_client = chromadb.Client() 

# create a new table collection "support_tickets"
collection = chromadb_client.create_collection(
    name="support_tickets"
)

# documents
documents = [
    "Payment failed during checkout",
    "Order shipped yesterday",
    "User cannot login to account",
    "Refund has been processed",
    "Product price is too high",
    "Inventory stock is low"
]

# every document needs id
ids = [
    "1",
    "2",
    "3",
    "4",
    "5",
    "6"
]

# store data
collection.add(
    documents=documents,
    ids=ids
)

# input query from user
query = input("Enter query?")


# search data by user query
results = collection.query(
    query_texts=[query],
    n_results=1
)

print(results["documents"][0][0])