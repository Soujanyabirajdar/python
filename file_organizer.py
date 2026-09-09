import time
import shutil
import logging
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

WATCH_FOLDER = Path.home() / "Downloads"

DRY_RUN = False

CATEGORIES = {
    "Images":    [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".heic"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".rtf", ".odt", ".csv", ".xlsx", ".xls", ".pptx", ".ppt"],
    "Videos":    [".mp4", ".mov", ".avi", ".mkv", ".wmv"],
    "Music":     [".mp3", ".wav", ".flac", ".aac", ".m4a"],
    "Archives":  [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Installers": [".exe", ".msi"],
    "Code":      [".py", ".js", ".html", ".css", ".json", ".java", ".cpp", ".c", ".ipynb"],
}

SETTLE_DELAY = 2

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("organizer")

def get_category(file_path: Path) -> str:
    ext = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"

def unique_destination(dest_folder: Path, filename: str) -> Path:
    """Avoid overwriting files with the same name by appending (1), (2), etc."""
    dest = dest_folder / filename
    if not dest.exists():
        return dest

    stem, suffix = dest.stem, dest.suffix
    counter = 1
    while True:
        candidate = dest_folder / f"{stem} ({counter}){suffix}"
        if not candidate.exists():
            return candidate
        counter += 1

def organize_file(file_path: Path):
    if not file_path.exists() or not file_path.is_file():
        return

    if file_path.suffix.lower() in (".tmp", ".crdownload", ".part"):
        return

    category = get_category(file_path)
    dest_folder = WATCH_FOLDER / category
    dest_path = unique_destination(dest_folder, file_path.name)

    if DRY_RUN:
        log.info(f"[DRY RUN] Would move: {file_path.name} -> {category}/")
        return

    try:
        dest_folder.mkdir(exist_ok=True)
        shutil.move(str(file_path), str(dest_path))
        log.info(f"Moved: {file_path.name} -> {category}/")
    except Exception as e:
        log.warning(f"Could not move {file_path.name}: {e}")

def organize_existing_files():
    """Sort files already sitting in the folder before watching starts."""
    log.info("Organizing existing files...")
    for item in WATCH_FOLDER.iterdir():
        if item.is_file():
            organize_file(item)

class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        file_path = Path(event.src_path)
        time.sleep(SETTLE_DELAY)  
        organize_file(file_path)

    def on_moved(self, event):
        if event.is_directory:
            return
        file_path = Path(event.dest_path)
        organize_file(file_path)

def main():
    if not WATCH_FOLDER.exists():
        log.error(f"Watch folder does not exist: {WATCH_FOLDER}")
        return

    log.info(f"Watching folder: {WATCH_FOLDER}")
    log.info(f"Dry run: {DRY_RUN}")

    organize_existing_files()

    event_handler = Handler()
    observer = Observer()
    observer.schedule(event_handler, str(WATCH_FOLDER), recursive=False)
    observer.start()

    log.info("Watching for new files... (Ctrl+C to stop)")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        log.info("Stopped.")
    observer.join()

if __name__ == "__main__":
    main()