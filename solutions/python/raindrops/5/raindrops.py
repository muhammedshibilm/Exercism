"""Convert numbers into raindrop sounds based on factor divisibility."""

def convert(number: int) -> str:
    """Convert an integer into raindrop sounds based on its factors.

   Parameters: number (int): Integer to check for divisibility by 3, 5, and 7.

   Returns: str: Combined raindrop sounds ("Pling", "Plang", "Plong"), or the number as text if no factors match.
   """
    result: str=""
    if number %3 ==0 :
        result+="Pling"
    if number % 5 == 0:
        result+="Plang"
    if number % 7 == 0:
        result+="Plong"

    if result:
        return result
    
    return str(number)