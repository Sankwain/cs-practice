from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


charts = Path(__file__).resolve().parent / "charts"
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]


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

    fig, ax = plt.subplots(layout="constrained")
    ax.hist(travel_minutes, bins=6, edgecolor="white", color="steelblue")
    ax.set(title="Время на дорогу до университета", xlabel="Время, мин", ylabel="Число студентов")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    fig.savefig(charts / "03_travel_time.png")
    plt.close(fig)

    fig, ax = plt.subplots(layout="constrained")
    ax.scatter(study_hours, test_score, s=70, alpha=0.7)
    ax.set(title="Подготовка и результат теста", xlabel="Подготовка, часы", ylabel="Баллы")
    fig.savefig(charts / "04_study_score.png")
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4), layout="constrained")
    draw_library(axes[0])
    draw_courses(axes[1])
    fig.suptitle("Данные студенческого кампуса")
    fig.savefig(charts / "05_two_panels.png")
    plt.close(fig)


if __name__ == "__main__":
    main()
