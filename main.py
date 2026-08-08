import time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Define target directory to watch and destination folders
WATCH_DIR = Path.home() / "Descargas"
DEST_IMAGES = WATCH_DIR / "Organized_Images"
DEST_DOCS = WATCH_DIR / "Organized_Docs"

class MediaHandler(FileSystemEventHandler):
    def on_created(self, event):
        # Ignore directory creation events
        if event.is_directory:
            return

        file_path = Path(event.src_path)
        
        # Wait briefly to ensure file transfer or write operation completed
        time.sleep(1)
        self.process_file(file_path)

    def process_file(self, file_path):
        ext = file_path.suffix.lower()

        # Handle image extensions
        if ext in [".jpg", ".jpeg", ".png", ".webp", ".gif"]:
            DEST_IMAGES.mkdir(exist_ok=True)
            destination = DEST_IMAGES / file_path.name
            file_path.rename(destination)
            print(f"Moved image: {file_path.name} -> {DEST_IMAGES}")

        # Handle document extensions
        elif ext in [".pdf", ".docx", ".txt", ".csv"]:
            DEST_DOCS.mkdir(exist_ok=True)
            destination = DEST_DOCS / file_path.name
            file_path.rename(destination)
            print(f"Moved document: {file_path.name} -> {DEST_DOCS}")

if __name__ == "__main__":
    event_handler = MediaHandler()
    observer = Observer()
    observer.schedule(event_handler, str(WATCH_DIR), recursive=False)
    observer.start()

    print(f"Monitoring folder: {WATCH_DIR}")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nMonitoring stopped.")
    observer.join()
