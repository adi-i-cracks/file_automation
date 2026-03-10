"""
File Organizer Bot
==================
Author  : ADITYA GOND
Version : 1.0
Purpose : Automatically organizes files in a folder by type, date, or keyword.
          Ideal for automating repetitive file management tasks in corporate environments.
"""

import os
import shutil
import logging
import argparse
from datetime import datetime
from pathlib import Path

# ──────────────────────────────────────────────
#  CONFIGURATION
# ──────────────────────────────────────────────

FILE_TYPE_MAP = {
    "Images"     : [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents"  : [".pdf", ".doc", ".docx", ".txt", ".pptx", ".xlsx", ".csv"],
    "Videos"     : [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Audio"      : [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Code"       : [".py", ".java", ".c", ".cpp", ".js", ".html", ".css", ".ts"],
    "Archives"   : [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Data"       : [".json", ".xml", ".yaml", ".yml", ".sql"],
    "Others"     : []   # catch-all
}

# ──────────────────────────────────────────────
#  LOGGING SETUP
# ──────────────────────────────────────────────

def setup_logger(log_dir: Path) -> logging.Logger:
    """Creates a logger that writes to both console and a log file."""
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / f"organizer_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

    logger = logging.getLogger("FileOrganizerBot")
    logger.setLevel(logging.DEBUG)

    fmt = logging.Formatter("%(asctime)s  [%(levelname)s]  %(message)s", "%H:%M:%S")

    # Console handler
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    # File handler
    fh = logging.FileHandler(log_file)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    logger.info(f"Log file created → {log_file}")
    return logger


# ──────────────────────────────────────────────
#  CORE FUNCTIONS
# ──────────────────────────────────────────────

def get_file_category(extension: str) -> str:
    """Returns the category folder name for a given file extension."""
    ext = extension.lower()
    for category, extensions in FILE_TYPE_MAP.items():
        if ext in extensions:
            return category
    return "Others"


def move_file(src: Path, dest_folder: Path, logger: logging.Logger, dry_run: bool = False):
    """
    Moves a file to the destination folder.
    If a file with the same name exists, appends a timestamp to avoid overwriting.
    """
    dest_folder.mkdir(parents=True, exist_ok=True)
    dest = dest_folder / src.name

    # Avoid overwrite — append timestamp if file already exists
    if dest.exists():
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        dest = dest_folder / f"{src.stem}_{timestamp}{src.suffix}"

    if dry_run:
        logger.info(f"[DRY RUN] Would move: {src.name}  →  {dest_folder.name}/")
    else:
        shutil.move(str(src), str(dest))
        logger.info(f"Moved: {src.name}  →  {dest_folder.name}/")


def organize_by_type(source: Path, output: Path, logger: logging.Logger, dry_run: bool):
    """Sorts files into subfolders based on their file type/extension."""
    logger.info("── Mode: SORT BY TYPE ──")
    files = [f for f in source.iterdir() if f.is_file()]

    if not files:
        logger.warning("No files found in the source folder.")
        return

    counts = {}
    for file in files:
        category = get_file_category(file.suffix)
        dest_folder = output / category
        move_file(file, dest_folder, logger, dry_run)
        counts[category] = counts.get(category, 0) + 1

    logger.info("── Summary ──")
    for cat, count in counts.items():
        logger.info(f"  {cat}: {count} file(s)")


def organize_by_date(source: Path, output: Path, logger: logging.Logger, dry_run: bool):
    """Sorts files into subfolders like YYYY/Month based on their last modified date."""
    logger.info("── Mode: SORT BY DATE ──")
    files = [f for f in source.iterdir() if f.is_file()]

    if not files:
        logger.warning("No files found in the source folder.")
        return

    for file in files:
        mod_time = datetime.fromtimestamp(file.stat().st_mtime)
        year  = str(mod_time.year)
        month = mod_time.strftime("%m-%B")        # e.g. "03-March"
        dest_folder = output / year / month
        move_file(file, dest_folder, logger, dry_run)


def organize_by_keyword(source: Path, output: Path, keywords: list, logger: logging.Logger, dry_run: bool):
    """
    Sorts files into subfolders named after matching keywords found in the filename.
    Files that don't match any keyword go into 'Unmatched'.
    """
    logger.info(f"── Mode: SORT BY KEYWORD  |  Keywords: {keywords} ──")
    files = [f for f in source.iterdir() if f.is_file()]

    if not files:
        logger.warning("No files found in the source folder.")
        return

    for file in files:
        matched = False
        for keyword in keywords:
            if keyword.lower() in file.name.lower():
                dest_folder = output / keyword.capitalize()
                move_file(file, dest_folder, logger, dry_run)
                matched = True
                break
        if not matched:
            dest_folder = output / "Unmatched"
            move_file(file, dest_folder, logger, dry_run)


# ──────────────────────────────────────────────
#  REPORT GENERATOR
# ──────────────────────────────────────────────

def generate_report(output: Path, logger: logging.Logger):
    """Prints a final summary of the output directory structure."""
    logger.info("\n── Final Folder Structure ──")
    for folder in sorted(output.iterdir()):
        if folder.is_dir():
            count = len(list(folder.rglob("*.*")))
            logger.info(f"  📁 {folder.name}/  ({count} file(s))")


# ──────────────────────────────────────────────
#  CLI ARGUMENT PARSER
# ──────────────────────────────────────────────

def parse_args():
    parser = argparse.ArgumentParser(
        description="📁 File Organizer Bot — Auto-sort files by type, date, or keyword.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("source",  type=str, help="Path to the folder you want to organize")
    parser.add_argument("--mode",  type=str, choices=["type", "date", "keyword"], default="type",
                        help="Sorting mode:\n  type    → Sort by file type (default)\n  date    → Sort by modified date\n  keyword → Sort by keyword in filename")
    parser.add_argument("--output", type=str, default=None,
                        help="Output folder path (default: 'Organized' inside source folder)")
    parser.add_argument("--keywords", nargs="+", default=["invoice", "report", "photo", "resume"],
                        help="Keywords to match (used only in keyword mode)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Preview what will happen without actually moving files")
    return parser.parse_args()


# ──────────────────────────────────────────────
#  MAIN
# ──────────────────────────────────────────────

def main():
    args = parse_args()

    source = Path(args.source).resolve()
    if not source.exists() or not source.is_dir():
        print(f"❌ Error: Source folder '{source}' does not exist.")
        return

    output  = Path(args.output).resolve() if args.output else source / "Organized"
    log_dir = source / "Logs"
    logger  = setup_logger(log_dir)

    logger.info("=" * 50)
    logger.info("  FILE ORGANIZER BOT  🤖")
    logger.info("=" * 50)
    logger.info(f"Source  : {source}")
    logger.info(f"Output  : {output}")
    logger.info(f"Mode    : {args.mode.upper()}")
    logger.info(f"Dry Run : {'YES — no files will be moved' if args.dry_run else 'NO'}")
    logger.info("=" * 50)

    if args.mode == "type":
        organize_by_type(source, output, logger, args.dry_run)
    elif args.mode == "date":
        organize_by_date(source, output, logger, args.dry_run)
    elif args.mode == "keyword":
        organize_by_keyword(source, output, args.keywords, logger, args.dry_run)

    generate_report(output, logger)
    logger.info("✅ Done! Files organized successfully.")


if __name__ == "__main__":
    main()
