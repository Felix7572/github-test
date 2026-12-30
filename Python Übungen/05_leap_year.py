def is_leap_year(year: int) -> bool:
    """Checks if year as int is leap year"""
    if year <= 0 or type(year) != int:
        raise ValueError("Please enter valid year")
    elif year % 100 == 0 and year % 400 != 0:
        return False
    else:
        return True
