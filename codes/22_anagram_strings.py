def is_anagram(first, second):
    a = first.replace(" ", "").lower()
    b = second.replace(" ", "").lower()
    return len(a) == len(b) and all(a.count(c) == b.count(c) for c in a)
