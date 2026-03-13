from sentence_transformers import SentenceTransformer
import endee

model = SentenceTransformer('all-MiniLM-L6-v2')
db = endee.Client()

def search(query):

    query_vector = model.encode(query)

    results = db.search(
        vector=query_vector.tolist(),
        top_k=5
    )

    return results