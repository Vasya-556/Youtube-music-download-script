import yt_dlp
import os
from datetime import datetime
import subprocess
import sys

def download_audio(link, file_name):
    outtmpl = f"{file_name}.%(ext)s"
    options = {
        "format": "bestaudio/best",
        "outtmpl": outtmpl,
        "quiet": True,
        "no_warnings": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]
    }
    yt_dlp.YoutubeDL(options).download([link])

def get_video_metadata(link):
    options = {
        "quiet" : True,
        "no_warnings": True,
        "skip_download": True
    }
    ydl = yt_dlp.YoutubeDL(options)
    info_dict = ydl.extract_info(link, download=False)
    return info_dict

def trim_audio(folder, chapters):
    for i, ch in enumerate(chapters, 1):
        start = ch["start_time"]
        end = ch["end_time"]
        title = ch["title"]
        safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in title)
        output_file = os.path.join(folder, f"{i:02d}-{safe_title}.mp3")
        subprocess.run([
            "ffmpeg",
            "-i", f"{folder}/full_audio" + ".mp3",
            "-ss", str(start),
            "-to", str(end),
            "-c", "copy",
            output_file
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # ffmpeg -i "full_audio.mp3" -ss f{ch:start_time} -to f{ch:end_time} f"{chapter["title"]}.mp3"

def main(url):
    now = datetime.now()
    timestamp_str = now.strftime("%d-%m-%Y_%H-%M")
    os.makedirs(timestamp_str, exist_ok=True)
    download_audio(url, f"{timestamp_str}/full_audio")
    t = get_video_metadata(url)
    video_name = t.get("title")
    with open(f"{timestamp_str}/title.txt", "a") as f:
        f.write(video_name)

    chapters = t.get("chapters", [])
    if chapters:
        trim_audio(f"{timestamp_str}", chapters)

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print("Please provide at least one YouTube link as an argument.")
        sys.exit(1)
    for i in args:
        main(i)