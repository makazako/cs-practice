"""Точка входа проекта."""
from pathlib import Path
from src.load_data import load_movies, count_rows
from src.analysis import analyze
from src.visualization import make_charts

def main():
    root = Path(__file__).resolve().parent
    data_file = root / "data" / "source.csv"
    if not data_file.exists():
        print("Не найден data/source.csv. Скачайте tmdb_5000_movies.csv и сохраните его под этим именем.")
        return
    rows_read = count_rows(data_file)
    movies = load_movies(data_file)
    print(f"Прочитано строк CSV: {rows_read}; строк с корректной датой: {len(movies)}")
    result = analyze(movies, rows_read)
    make_charts(result)
    print("\nРезультаты:")
    print((root / "results" / "answers.txt").read_text(encoding="utf-8"))
    print("Графики сохранены в папке charts/.")

if __name__ == "__main__":
    main()
