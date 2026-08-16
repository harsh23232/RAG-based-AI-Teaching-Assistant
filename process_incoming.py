import pandas as pd 
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np 
import joblib 
import requests


def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        # "model": "deepseek-r1",
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2
        }
    })

    return r.json()


def format_timestamp(seconds):
    seconds = int(seconds)
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    if hours:
        return f"{hours}:{minutes:02d}:{seconds:02d}"
    return f"{minutes}:{seconds:02d}"

df = joblib.load('embeddings.joblib')


incoming_query = input("Ask a Question: ")
question_embedding = create_embedding([incoming_query])[0] 

# Find similarities of question_embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding']).shape)
similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
# print(similarities)
top_results = 5
max_indx = similarities.argsort()[::-1][0:top_results]
# print(max_indx)
new_df = df.loc[max_indx] 
# print(new_df[["title", "number", "text"]])
new_df = new_df.copy()
new_df["start_time"] = new_df["start"].apply(format_timestamp)
new_df["end_time"] = new_df["end"].apply(format_timestamp)

prompt = f'''You are a course assistant for a web development course. Answer only from the retrieved subtitle chunks below.

Retrieved subtitle chunks with video title, video number, timestamps, and text:

{new_df[["title", "number", "start_time", "end_time", "text"]].to_json(orient="records")}
---------------------------------
User question: "{incoming_query}"

Instructions:
- If the retrieved chunks contain relevant course information, answer directly. Do not refuse.
- Mention the most relevant video title, video number, and timestamp.
- Use the provided start_time and end_time values exactly when mentioning timestamps.
- If multiple chunks are relevant, summarize them briefly.
- If the retrieved chunks are clearly unrelated to the user question, say: "I can only answer questions related to the course content."
- Do not mention JSON, embeddings, retrieval, or internal formatting.
'''
with open("prompt.txt", "w") as f:
    f.write(prompt)

response = inference(prompt)["response"]
print(response)

with open("response.txt", "w") as f:
    f.write(response)
# for index, item in new_df.iterrows():
#     print(index, item["title"], item["number"], item["text"], item["start"], item["end"])
