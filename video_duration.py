"""
A script to calculate the duration of video files in a folder.

The script prompts the user for the full path to a folder, locates video files within it,
determines their duration, and saves the results to an Excel file
(video_durations.xlsx) in the same folder.

Columns in the resulting file:
    1) Video name
    2) Duration in h:mm:ss format

The duration is read from the container metadata using ffmpeg (via moviepy);
this method works reliably regardless of the codec (including H.265/HEVC), unlike
frame-counting approaches, which can fail with certain codecs or containers.
"""

import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Font
from moviepy import VideoFileClip

# File extensions considered as video
VIDEO_EXTENSIONS = {
    ".mp4", ".avi", ".mkv", ".mov", ".wmv",
    ".flv", ".webm", ".m4v", ".mpg", ".mpeg", ".3gp",
}


def get_video_duration_seconds(file_path: str) -> float:
    """Returns video duration in seconds, or -1 if it could not be determined."""
    try:
        with VideoFileClip(file_path) as clip:
            return clip.duration
    except Exception:
        return -1


def format_duration(seconds: float) -> str:
    """Formats seconds as an h:mm:ss string."""
    if seconds < 0:
        return "Could not determine"

    total_seconds = int(round(seconds))
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    secs = total_seconds % 60
    return f"{hours}:{minutes:02d}:{secs:02d}"


def find_video_files(folder_path: Path) -> list[Path]:
    """Finds video files in the folder (no recursion into subfolders)."""
    return sorted(
        f for f in folder_path.iterdir()
        if f.is_file() and f.suffix.lower() in VIDEO_EXTENSIONS
    )


def build_excel_report(video_files: list[Path], output_path: Path) -> None:
    """Creates an Excel file with video names and their duration."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Video Duration"

    # Header row
    ws["A1"] = "Название видео"
    ws["B1"] = "Длительность"
    ws["A1"].font = Font(bold=True)
    ws["B1"].font = Font(bold=True)

    row = 2
    for video_file in video_files:
        print(f"Processing: {video_file.name} ...")
        duration_seconds = get_video_duration_seconds(str(video_file))
        duration_str = format_duration(duration_seconds)

        ws.cell(row=row, column=1, value=video_file.name)
        ws.cell(row=row, column=2, value=duration_str)
        row += 1

    ws.column_dimensions["A"].width = 55
    ws.column_dimensions["B"].width = 15

    wb.save(output_path)


def main() -> None:
    folder_input = input("Введите абсолютный путь к папке с видео: ").strip().strip('"')
    folder_path = Path(folder_input)

    if not folder_path.is_dir():
        print(f"Ошибка: папка не найдена: {folder_path}")
        sys.exit(1)

    video_files = find_video_files(folder_path)

    if not video_files:
        print("В указанной папке не найдено видеофайлов поддерживаемых форматов.")
        sys.exit(0)

    print(f"Найдено видеофайлов: {len(video_files)}\n")

    output_path = folder_path / "video_durations.xlsx"
    build_excel_report(video_files, output_path)

    print(f"\nГотово! Файл сохранён: {output_path}")


if __name__ == "__main__":
    main()
