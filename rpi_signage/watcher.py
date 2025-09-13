import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from .player import start_vlc, VIDEO_DIR

class VideoDirHandler(FileSystemEventHandler):
    def on_any_event(self, event):
        if event.is_directory:
            return
        if event.src_path.lower().endswith((".mp4", ".avi", ".mkv", ".mov")):
            print("Video folder changed → reload playlist")
            start_vlc()

def run_watcher():
    start_vlc()
    event_handler = VideoDirHandler()
    observer = Observer()
    observer.schedule(event_handler, VIDEO_DIR, recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()