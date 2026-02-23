def check_str(s: str) -> bool:
    s = s.lower()
    clean = ""
    for ch in s:
        if ch.isalnum():
            clean += ch
    
    left = 0
    right = len(clean) - 1
    
    while left < right:
        if clean[left] != clean[right]:
            return False
        left += 1
        right -= 1
    
    return True