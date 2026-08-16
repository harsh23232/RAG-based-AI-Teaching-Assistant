# RAG-Based AI Teaching Assistant

A local Retrieval-Augmented Generation (RAG) assistant that answers course-related questions from video transcripts. The project converts course videos into audio, transcribes them with Whisper, stores timestamped transcript chunks, generates semantic embeddings with Ollama, and retrieves the most relevant chunks before asking a local LLM to produce a helpful answer.

## Features

- Convert videos to MP3 audio with FFmpeg.
- Transcribe Hindi course audio into English text with Whisper.
- Store timestamped transcript chunks as JSON.
- Generate local embeddings with Ollama `bge-m3`.
- Retrieve relevant chunks using cosine similarity.
- Generate final answers with Ollama `llama3.2`.
- Include video title, video number, and timestamps in answers.
- Run fully locally after model setup.

## Architecture

```mermaid
flowchart LR
    A["Course videos"] --> B["video_to_mp3.py"]
    B --> C["MP3 audio"]
    C --> D["mp3_to_json.py / Whisper"]
    D --> E["Timestamped JSON chunks"]
    E --> F["preprocess_json.py"]
    F --> G["embeddings.joblib"]
    H["User question"] --> I["process_incoming.py"]
    G --> I
    I --> J["Ollama bge-m3 embedding"]
    J --> K["Cosine similarity retrieval"]
    K --> L["Ollama llama3.2 answer"]
```

## Tech Stack

- Python
- OpenAI Whisper
- FFmpeg
- Ollama
- `bge-m3` embedding model
- `llama3.2` generation model
- pandas
- NumPy
- scikit-learn
- Joblib

## Project Structure

```text
.
├── audios/                 # Generated MP3 files, ignored by Git
├── jsons/                  # Timestamped transcript chunks
├── videos/                 # Source videos, ignored by Git
├── embeddings.joblib       # Prebuilt vector store for the included transcript data
├── mp3_to_json.py          # Audio transcription pipeline
├── preprocess_json.py      # Embedding generation pipeline
├── process_incoming.py     # RAG query and answer pipeline
├── video_to_mp3.py         # Video-to-audio conversion script
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Kartikharitwal/RAG-based-AI-Teaching-Assistant-.git
cd RAG-based-AI-Teaching-Assistant-
```

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Install FFmpeg and make sure `ffmpeg` is available in your terminal:

```bash
ffmpeg -version
```

4. Install Ollama and pull the required local models:

```bash
ollama pull bge-m3
ollama pull llama3.2
```

5. Confirm Ollama is running:

```bash
curl http://localhost:11434/api/tags
```

## How to Run

To ask questions using the included transcript data and prebuilt embeddings:

```bash
python process_incoming.py
```

Then enter a course-related question:

```text
Ask a Question: where is HTML taught in the class?
```

## Example Workflow

Use this workflow when adding your own videos:

1. Place videos in `videos/`.
2. Convert videos to MP3:

```bash
python video_to_mp3.py
```

3. Transcribe audio to JSON chunks:

```bash
python mp3_to_json.py
```

For faster transcription with lower accuracy:

```bash
WHISPER_MODEL=tiny python mp3_to_json.py
```

On Windows PowerShell:

```powershell
$env:WHISPER_MODEL="tiny"
python mp3_to_json.py
```

4. Rebuild embeddings:

```bash
python preprocess_json.py
```

5. Ask questions:

```bash
python process_incoming.py
```

## API Endpoints

This project does not expose a web API. It calls the local Ollama HTTP API:

- `POST http://localhost:11434/api/embed`
- `POST http://localhost:11434/api/generate`

## Example Screenshots

Screenshots are not included yet. Add terminal or demo screenshots to a future `docs/screenshots/` folder.

## Future Improvements

- Add a web UI for asking questions.
- Add configuration through environment variables.
- Add progress reporting for long transcription jobs.
- Add tests for JSON parsing, timestamp formatting, and retrieval.
- Support incremental embedding updates for newly added videos.
- Store large embeddings and media artifacts with Git LFS or external storage.

## License

This project is licensed under the MIT License.

## Author

Kartik Haritwal
