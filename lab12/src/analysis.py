"""Расчёты для исследования фильмов."""
import ast
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

MIN_VOTES = 50  # порог для сравнений рейтингов

def get_genres(raw_genres):
    """Безопасно извлекает названия жанров из JSON-подобной строки TMDB."""
    try:
        items = ast.literal_eval(raw_genres or "[]")
        return [item["name"] for item in items if isinstance(item, dict) and "name" in item]
    except (ValueError, SyntaxError, TypeError):
        return []

def average(values):
    return sum(values) / len(values) if values else 0.0

def group_ratings(movies, key_function):
    groups = defaultdict(list)
    for movie in movies:
        if movie["_votes"] >= MIN_VOTES and 0 < movie["_rating"] <= 10:
            key = key_function(movie)
            if key:
                groups[key].append(movie["_rating"])
    return {key: average(values) for key, values in groups.items()}

def analyze(movies, rows_read=None):
    rated = [m for m in movies if m["_votes"] >= MIN_VOTES and 0 < m["_rating"] <= 10]
    genre_values = defaultdict(list)
    year_values = defaultdict(list)
    for movie in rated:
        for genre in get_genres(movie.get("genres", "")):
            genre_values[genre].append(movie["_rating"])
        year_values[movie["_year"]].append(movie["_rating"])

    genre_avg = {g: average(v) for g, v in genre_values.items()}
    year_avg = {y: average(v) for y, v in year_values.items() if len(v) >= 5}

    best_genre = max(genre_avg, key=genre_avg.get) if genre_avg else "нет данных"
    comedy = [m["_rating"] for m in rated if "Comedy" in get_genres(m.get("genres", ""))]
    drama = [m["_rating"] for m in rated if "Drama" in get_genres(m.get("genres", ""))]

    # Производный показатель: кассовые сборы на минуту хронометража.
    revenue_per_minute = [
        m["_revenue"] / m["_runtime"]
        for m in movies if m["_revenue"] > 0 and m["_runtime"] > 0
    ]

    ratings = np.array([m["_rating"] for m in rated], dtype=float)
    runtimes = np.array([m["_runtime"] for m in rated if m["_runtime"] > 0], dtype=float)
    paired = [m for m in rated if m["_runtime"] > 0]
    table = np.array([[m["_runtime"], m["_rating"]] for m in paired], dtype=float)

    answers = [
        f"Строк прочитано из CSV: {rows_read if rows_read is not None else len(movies)}",
        f"Строк с корректной датой выпуска: {len(movies)}",
        f"Фильмов с рейтингом и не менее {MIN_VOTES} голосами: {len(rated)}",
        f"Средний рейтинг (0–10): {average([m['_rating'] for m in rated]):.2f}",
        f"Жанр с самым высоким средним рейтингом (при пороге {MIN_VOTES} голосов): {best_genre} — {genre_avg.get(best_genre, 0):.2f}",
        "Средний рейтинг по годам (учитываются годы минимум с 5 фильмами):",
    ]
    for year in sorted(year_avg):
        answers.append(f"  {year}: {year_avg[year]:.2f}")
    answers += [
        f"Сравнение Comedy и Drama: Comedy — {average(comedy):.2f} ({len(comedy)} фильмов); Drama — {average(drama):.2f} ({len(drama)} фильмов)",
        f"Средние кассовые сборы на минуту хронометража (только ненулевые revenue и runtime): {average(revenue_per_minute):,.2f} USD/мин",
    ]
    (RESULTS / "answers.txt").write_text("\n".join(answers) + "\n", encoding="utf-8")

    # Экспорт для DataLens: отдельная строка на каждый жанр фильма.
    import csv
    with open(RESULTS / "datalens_movies.csv", "w", encoding="utf-8-sig", newline="") as out:
        fields = ["title", "release_date", "release_year", "genre", "vote_average",
                  "vote_count", "runtime", "revenue", "original_language", "status"]
        writer = csv.DictWriter(out, fieldnames=fields)
        writer.writeheader()
        for movie in movies:
            genres = get_genres(movie.get("genres", ""))
            for genre in (genres or ["Unknown"]):
                writer.writerow({
                    "title": movie.get("title", ""),
                    "release_date": movie.get("release_date", ""),
                    "release_year": movie["_year"],
                    "genre": genre,
                    "vote_average": movie["_rating"],
                    "vote_count": movie["_votes"],
                    "runtime": movie["_runtime"],
                    "revenue": movie["_revenue"],
                    "original_language": movie.get("original_language", ""),
                    "status": movie.get("status", ""),
                })

    numpy_lines = [
        f"ratings.shape = {ratings.shape}",
        f"ratings.mean() = {ratings.mean():.3f}" if ratings.size else "ratings.mean() = нет данных",
        f"ratings.max() = {ratings.max():.3f}" if ratings.size else "ratings.max() = нет данных",
        f"Количество рейтингов выше среднего = {int(np.sum(ratings > ratings.mean())) if ratings.size else 0}",
        f"table.shape = {table.shape}",
        "Первые три строки и два столбца [runtime, vote_average]:",
        str(table[:3, :2]),
    ]
    (RESULTS / "numpy.txt").write_text("\n".join(numpy_lines) + "\n", encoding="utf-8")

    return {
        "rated": rated, "genre_avg": genre_avg, "year_avg": year_avg,
        "comedy_avg": average(comedy), "drama_avg": average(drama),
        "revenue_per_minute": revenue_per_minute, "ratings": ratings,
        "table": table,
    }
