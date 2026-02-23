def get_longest_word( s: str) -> str:
    words = s.split()
    
    longest = max(words, key=len)
    
    return longest