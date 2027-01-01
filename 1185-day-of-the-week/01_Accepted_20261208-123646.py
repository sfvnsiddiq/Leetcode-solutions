class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        import datetime

        date = datetime.date(year, month, day)

        return date.strftime("%A")