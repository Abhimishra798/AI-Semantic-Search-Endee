from sentence_transformers import SentenceTransformer
import pandas as pd
import endee

model = SentenceTransformer('all-MiniLM-L6-v2')

data = pd.read_csv("data/questions.csv")

embeddings = model.encode(data["question"].tolist())

db = endee.Client()

for i, emb in enumerate(embeddings):
    db.insert(
        id=i,
        vector=emb.tolist(),
        metadata={"question": data["question"][i]}
    )

print("Data inserted successfully")