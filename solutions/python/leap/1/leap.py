def leap_year(year: int) -> bool:
    """
    Finding the year is leap year or not

    param : int -> Year used the formate YYYY
    return : bool -> If the year is leap year then return True otherwise  False
    """
    if year % 4 ==0 and not  year % 100 ==0:
        return True
    if year % 400  == 0:
        return True
    
    return False