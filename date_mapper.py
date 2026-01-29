import datetime

def week_day_to_date(year: int, week: int, day: int) -> datetime.date:
    jan1 = datetime.date(year, 1, 1)
    jan1_github_weekday = (jan1.weekday() + 1) % 7

    first_sunday = jan1 - datetime.timedelta(days=jan1_github_weekday)
    return first_sunday + datetime.timedelta(weeks=week, days=day)
