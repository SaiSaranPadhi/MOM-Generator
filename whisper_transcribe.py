import whisper

model = whisper.load_model("base")

result = model.transcribe("sample_audio/meeting.mp3")

print("\n--- TRANSCRIPT ---\n")
print(result["text"])