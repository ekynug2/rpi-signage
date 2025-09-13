import os
import subprocess

VIDEO_DIR = "/home/pi/videos"
vlc_process = None

def start_vlc():
    global vlc_process
    files = [f for f in os.listdir(VIDEO_DIR) if f.lower().endswith((".mp4", ".avi", ".mkv", ".mov"))]
    files.sort()
    if not files:
        return

    playlist = [os.path.join(VIDEO_DIR, f) for f in files]

    if vlc_process and vlc_process.poll() is None:
        vlc_process.terminate()
        vlc_process.wait()

    vlc_process = subprocess.Popen([
        "cvlc",
        "--fullscreen",
        "--no-video-title-show",
        "--loop",
        "--quiet"
    ] + playlist)

def stop_vlc():
    global vlc_process
    if vlc_process and vlc_process.poll() is None:
        vlc_process.terminate()
        vlc_process.wait()