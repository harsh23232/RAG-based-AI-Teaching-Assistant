# Architecture Notes

The assistant follows a simple local RAG pipeline:

1. `video_to_mp3.py` extracts audio from videos in `videos/`.
2. `mp3_to_json.py` uses Whisper to generate timestamped transcript chunks.
3. `preprocess_json.py` creates embeddings for each chunk with Ollama `bge-m3`.
4. `process_incoming.py` embeds the user query, retrieves similar chunks, and asks `llama3.2` to answer using the retrieved context.

Generated media files are intentionally not tracked in Git. The repository includes transcript JSON files and a prebuilt `embeddings.joblib` index so the query flow can run immediately after setup.

