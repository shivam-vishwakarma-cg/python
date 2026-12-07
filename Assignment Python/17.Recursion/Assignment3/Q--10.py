def is_palindrome(word: str):
    def check(left: int, right: int) -> bool:
        if left >= right:
            return True
        if word[left] != word[right]:
            return False
        return check(left + 1, right - 1)

    return check(0, len(word) - 1)