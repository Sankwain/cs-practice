from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


charts = Path(__file__).resolve().parent / "charts"
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]


def draw_library(ax):
    ax.plot(days, visitors, marker="o")
    ax.set(title="Посещения библиотеки за неделю", xlabel="День недели", ylabel="Посетители, чел.")
    ax.grid(alpha=0.3)


def draw_courses(ax):
    bars = ax.bar(courses, students, color="steelblue")
    ax.bar_label(bars, padding=3)
    ax.set(title="Запись на факультативы", xlabel="Факультатив", ylabel="Студенты, чел.", ylim=(0, 40))


def main():
    charts.mkdir(exist_ok=True)

    fig, ax = plt.subplots(layout="constrained")
    draw_library(ax)
    fig.savefig(charts / "01_library.png")
    plt.close(fig)

    fig, ax = plt.subplots(layout="constrained")
    draw_courses(ax)
    fig.savefig(charts / "02_courses.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
