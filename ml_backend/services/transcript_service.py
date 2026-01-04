import subprocess
import os
import json
import tempfile

def fetch_transcript(video_id: str) -> str:
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            cmd = [
                "yt-dlp",
                "--skip-download",
                "--write-auto-sub",
                "--sub-lang", "en",
                "--sub-format", "json3",
                "-o", os.path.join(tmpdir, "%(id)s"),
                f"https://www.youtube.com/watch?v={video_id}"
            ]

            subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

            for file in os.listdir(tmpdir):
                if file.endswith(".json3"):
                    with open(os.path.join(tmpdir, file), "r", encoding="utf-8") as f:
                        data = json.load(f)
                        events = data.get("events", [])
                        texts = []
                        for e in events:
                            segs = e.get("segs")
                            if segs:
                                texts.append(" ".join(s["utf8"] for s in segs))
                        return " ".join(texts)

        return ""
    except Exception as e:
        print("yt-dlp caption error:", e)
        return ""
