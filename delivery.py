"""Works out what a delivery costs. It's small on purpose."""


def standard_fee(weight):
    """Up to 5 kg costs 4. Anything heavier costs 9."""
    if weight <= 5:
        return 4
    return 9


def express_fee(weight):
    """Twice the standard fee, plus 3 for a heavy parcel."""
    fee = standard_fee(weight) * 2
    if wieght > 5:
        fee = fee + 3
    return fee


def delivery_days(express):
    """Express arrives the next day."""
    if express:
        return 1
    return 4
