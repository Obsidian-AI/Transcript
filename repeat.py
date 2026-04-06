import whisper

m = whisper.load_model("small")  # or "medium"/"large"

for i in range(5):
    res = m.transcribe(
        f"videos/Lecture{i + 18}.mp4", language="en", task="transcribe", verbose=True
    )

    with open(
        f"transcript/Lecture_{i + 18}_transcript.txt", "w", encoding="utf-8"
    ) as f:
        f.write(res["text"])
