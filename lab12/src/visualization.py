"""Построение графиков Matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CHARTS = ROOT / "charts"
CHARTS.mkdir(exist_ok=True)

def make_charts(result):
    rated = result["rated"]
    if not rated:
        raise ValueError("Нет фильмов, подходящих для построения графиков.")

    # 1. Линия: средний рейтинг по годам.
    years = sorted(result["year_avg"])
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(years, [result["year_avg"][y] for y in years], marker="o")
    ax.set_title("Средний рейтинг фильмов по годам")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Средний рейтинг (0–10)")
    ax.grid(True, alpha=0.3)
    fig.savefig(CHARTS / "01_rating_by_year.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы: средний рейтинг по жанрам.
    genres = sorted(result["genre_avg"], key=result["genre_avg"].get, reverse=True)
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(genres, [result["genre_avg"][g] for g in genres])
    ax.set_title("Средний рейтинг по жанрам")
    ax.set_xlabel("Жанр")
    ax.set_ylabel("Средний рейтинг (0–10)")
    ax.set_ylim(0, 10)
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    fig.savefig(CHARTS / "02_rating_by_genre.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма: распределение рейтингов.
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(result["ratings"], bins=10, edgecolor="black")
    ax.set_title("Распределение рейтингов фильмов")
    ax.set_xlabel("Рейтинг (0–10)")
    ax.set_ylabel("Количество фильмов")
    fig.savefig(CHARTS / "03_rating_histogram.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Scatter: длительность и рейтинг.
    table = result["table"]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.scatter(table[:, 0], table[:, 1], alpha=0.45, s=18)
    ax.set_title("Связь длительности фильма и рейтинга")
    ax.set_xlabel("Длительность, минуты")
    ax.set_ylabel("Рейтинг (0–10)")
    fig.savefig(CHARTS / "04_runtime_vs_rating.png", dpi=160, bbox_inches="tight")
    plt.close(fig)
