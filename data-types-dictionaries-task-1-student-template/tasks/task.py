from typing import Dict


def get_dict(text: str) -> dict:
    text = text.lower()
    
    freq = {}
    
    for ch in text:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    
    return freq