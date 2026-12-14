
from pathlib import Path
import shutil

print("MagicBurst Automation Started!")

# Check FFmpeg
if shutil.which("ffmpeg"):
    print("FFmpeg is installed!")
else:
    print("FFmpeg is not installed yet.")

# Check video folder
video_folder = Path("videos")
video_folder.mkdir(exist_ok=True)

videos = list(video_folder.glob("*.mp4"))

print("Videos found:", len(videos))

print("MagicBurst setup completed!")
