# RAG = Retrieval + Generation
# Step 1: Retrieve from 12000 past attacks
# Step 2: Generate answer using retrieved docs
query = "Is this email phishing?"
retrieved = ["Past phishing email 1", "Past phishing email 2"]
print(f"Query: {query}")
print(f"Retrieved: {retrieved}")
print("Generated: 92% Phishing - Because similar to past")
