def is_armstrong_number(number: int) -> bool:
    """
    Checking whether number is armstrong or not
    param: number -> Random Number
    return: bool -> If its armstrong then return True else False
    """


    number_length = len(str(number))

    reuslt_number = sum( int(i) ** number_length for i in str(number) )
    return reuslt_number == number