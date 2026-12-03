import string

def is_pangram(sentence: str) -> bool:
    """
    Check if the given sentence is a pangram.

    param sentence: str - The sentence to check.
    return: bool - True if the sentence is a pangram, False otherwise.
    """
    return all(letter in sentence.lower() for letter in string.ascii_lowercase)