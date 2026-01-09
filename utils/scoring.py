def compute_score(raw_score: int, max_score: int) -> int:
    if max_score == 0:
        return 0
    return round((raw_score / max_score) * 100)
