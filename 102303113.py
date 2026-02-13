import sys
import os
import shutil
from yt_dlp import YoutubeDL
from pydub import AudioSegment

def error(msg):
    print("Error:", msg)
    sys.exit(1)

def main():
    if len(sys.argv) != 5:
        error("Usage: python <program.py> <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>")

    singer = sys.argv[1]

    try:
        n_videos = int(sys.argv[2])
        duration = int(sys.argv[3])
    except ValueError:
        error("NumberOfVideos and AudioDuration must be integers")

    output_file = sys.argv[4]

    if n_videos <= 10:
        error("NumberOfVideos must be greater than 10")

    if duration <= 20:
        error("AudioDuration must be greater than 20 seconds")

    os.makedirs("videos", exist_ok=True)
    os.makedirs("audios", exist_ok=True)
    os.makedirs("clips", exist_ok=True)

    print("Downloading videos...")
    ydl_opts = {
        'format': 'mp4',
        'outtmpl': 'videos/%(id)s.%(ext)s',
        'quiet': True
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([f"ytsearch{n_videos}:{singer} songs"])

    print("Converting videos to audio...")
    for v in os.listdir("videos"):
        audio = AudioSegment.from_file(f"videos/{v}")
        audio.export(f"audios/{v.split('.')[0]}.mp3", format="mp3")

    print("Cutting audio...")
    clips = []
    for a in os.listdir("audios"):
        audio = AudioSegment.from_mp3(f"audios/{a}")
        clip = audio[:duration * 1000]
        clip.export(f"clips/{a}", format="mp3")
        clips.append(clip)

    print("Merging audio...")
    final_audio = AudioSegment.empty()
    for c in clips:
        final_audio += c

    final_audio.export(output_file, format="mp3")

    shutil.rmtree("videos")
    shutil.rmtree("audios")
    shutil.rmtree("clips")

    print("SUCCESS! Output file:", output_file)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        error(str(e))
