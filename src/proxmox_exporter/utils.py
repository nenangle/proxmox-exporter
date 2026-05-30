_time_mapping = {
    "s": 1.0,
    "m": 60.0,
    "h": 3600.0
}

def string_time_to_float(stime: str) -> float:
    if stime and stime[-1].isalpha():
        multiplier = _time_mapping.get(stime[-1], 1.0)
        time_value = float(stime[:-1])
        return time_value * multiplier
    return float(stime)