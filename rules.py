MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_TOTAL_SAR = 100


def can_create(people, total_sar):
    if not isinstance(people, int) or isinstance(people, bool):
        return False
    if not isinstance(total_sar, (int, float)) or isinstance(total_sar, bool):
        return False
    return MIN_PEOPLE <= people <= MAX_PEOPLE and total_sar >= MIN_TOTAL_SAR


def order_status(total_sar):
    if not isinstance(total_sar, (int, float)) or isinstance(total_sar, bool):
        return "on_hold"
    if total_sar >= MIN_TOTAL_SAR:
        return "ready"
    return "on_hold"
