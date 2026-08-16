import whisper
import json
import os

model_name = os.environ.get("WHISPER_MODEL", "base")
model = whisper.load_model(model_name)

audios = os.listdir("audios")

for audio in audios: 
    if("_" in audio):
        number, title = os.path.splitext(audio)[0].split("_", 1)
        print(number, title)
        result = model.transcribe(audio = f"audios/{audio}", 
        # result = model.transcribe(audio = f"audios/sample.mp3", 
                              language="hi",
                              task="translate",
                              word_timestamps=False )
        
        chunks = []
        for segment in result["segments"]:
            chunks.append({"number": number, "title":title, "start": segment["start"], "end": segment["end"], "text": segment["text"]})
        
        chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

        with open(f"jsons/{audio}.json", "w") as f:
            json.dump(chunks_with_metadata,f)
