# Video Duration Counter

Консольная программа на Python 3.11, которая считает длительность всех
видеофайлов в указанной папке и сохраняет результат в Excel-файл
`video_durations.xlsx` в этой же папке.

Итоговый файл содержит два столбца:
1. **Название видео**
2. **Длительность** в формате `h:mm:ss`

Длительность читается из метаданных контейнера через ffmpeg (библиотека
`moviepy`), поэтому корректно работает для любых кодеков, включая H.265/HEVC.

Поддерживаемые форматы: `.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`, `.flv`, `.webm`, `.m4v`, `.mpg`, `.mpeg`, `.3gp`.
Поиск ведётся только в указанной папке, без вложенных подпапок.

## Быстрый старт

```
git clone https://github.com/Kent-PR/video-duration-counter.git
cd video-duration-counter
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python video_duration.py
```

Программа попросит ввести абсолютный путь к папке, например:

```
Введите абсолютный путь к папке с видео: D:\Videos\Отпуск
```

После обработки в этой папке появится файл `video_durations.xlsx`.
