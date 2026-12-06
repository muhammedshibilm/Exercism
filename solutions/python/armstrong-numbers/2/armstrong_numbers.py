def is_armstrong_number(number: int) -> bool:
    """
    Checking whether number is armstrong or not
    param: number -> Random Number
    return: bool -> If its armstrong then return True else False
    """

    number_length = len(str(number))

    result_number = sum(int(digit) ** number_length for digit in str(number))
    
    return result_number == number