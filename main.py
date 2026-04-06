import whisper

m = whisper.load_model("small")  # or "medium"/"large"

res = m.transcribe(f"videos/s0q1.mp4", language="en", task="transcribe", verbose=True)
with open(f"transcript/Lecture_6_transcript.txt", "w", encoding="utf-8") as f:
    f.write(res["text"])
