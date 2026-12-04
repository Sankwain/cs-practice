from math import isfinite


def parse_record(line: str) -> dict:
    parts = line.split(";")
    if len(parts) != 3:
        raise ValueError("В записи должно быть три поля")

    city, raw_temp, date = [part.strip() for part in parts]
    if not city or not date:
        raise ValueError("В записи пропущен город или дата")
    try:
        temperature = float(raw_temp.replace(",", "."))
    except ValueError as error:
        raise ValueError("Температура должна быть числом") from error
    if not isfinite(temperature):
        raise ValueError("Температура должна быть конечным числом")

    return {"city": city, "temperature": temperature, "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            records.append(parse_record(line))
        except ValueError:
            continue
    return records


def _city_means(records):
    totals = {}
    counts = {}
    for record in records:
        city = record.get("city")
        temp = record.get("temperature")
        if city is None or temp is None:
            continue
        totals[city] = totals.get(city, 0) + temp
        counts[city] = counts.get(city, 0) + 1
    return {city: total / counts[city] for city, total in totals.items()}


def average_by_city(records: list[dict]) -> dict:
    return {city: round(mean, 1) for city, mean in _city_means(records).items()}


def warmest_city(records: list[dict]) -> str:
    means = _city_means(records)
    if not means:
        return ""
    highest = max(means.values())
    return min(city for city in means if means[city] == highest)
