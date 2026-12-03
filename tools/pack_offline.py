"""Package the same self-contained site for a classroom computer, without dev files."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = [
    "index.html", "styles.css", "app.js", "class-film.js",
    "assets/why.svg", "assets/facts.svg", "assets/practice.svg", "assets/action.svg",
    "assets/station-mark.svg", "assets/campaign-poster.svg", "assets/check-route.svg",
    "assets/class-script.txt", "assets/film-cover.jpg", "assets/campaign-film.mp4",
    "assets/fonts/bricolage.woff2", "assets/fonts/public-sans.woff2",
    "assets/fonts/bricolage-OFL.txt", "assets/fonts/public-sans-OFL.txt",
]
if __name__ == "__main__":
    output = ROOT / "Signal17-offline.zip"
    with ZipFile(output, "w", ZIP_DEFLATED, compresslevel=6) as archive:
        class_media = [name for name in ("assets/class-film.mp4", "assets/class-en.vtt", "assets/class-zh.vtt")
                       if (ROOT / name).is_file() and not (ROOT / name).is_symlink()]
        for name in PUBLIC + class_media:
            archive.write(ROOT / name, f"Signal17/{name}")
        archive.writestr("Signal17/START.txt",
                         "Signal 17 / 校园信号站\n\n"
                         "先解压整个文件夹，再双击 index.html。保留 assets 文件夹和旁边的文件。\n"
                         "指南、视频、情境题和清单都能离线使用；外部资料链接需要联网。\n\n"
                         "Unzip the entire folder, then open index.html. Keep the files and assets folder together.\n"
                         "The guide, film, scenarios and checklist work offline. External sources need an internet connection.\n")
    print(output.name, output.stat().st_size)
