"""Чтение исходного CSV без pandas."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "source.csv"

def load_movies(path=DATA_FILE):
    """Возвращает список словарей; пропускает строки без ключевой информации."""
    movies = []
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required = {"genres", "release_date", "vote_average", "vote_count", "runtime", "revenue"}
        if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
            raise ValueError("В CSV отсутствуют необходимые столбцы TMDB.")
        for row in reader:
            try:
                rating = float(row["vote_average"] or 0)
                votes = int(float(row["vote_count"] or 0))
                runtime = float(row["runtime"] or 0)
                revenue = float(row["revenue"] or 0)
                date = (row["release_date"] or "").strip()
                year = int(date[:4]) if len(date) >= 4 and date[:4].isdigit() else 0
                if year == 0:
                    continue
                row["_rating"] = rating
                row["_votes"] = votes
                row["_runtime"] = runtime
                row["_revenue"] = revenue
                row["_year"] = year
                movies.append(row)
            except (TypeError, ValueError):
                continue
    return movies


def count_rows(path=DATA_FILE):
    """Считает все строки данных в CSV, не включая строку заголовка."""
    with open(path, "r", encoding="utf-8-sig", newline="") as file:
        return sum(1 for _ in csv.DictReader(file))
