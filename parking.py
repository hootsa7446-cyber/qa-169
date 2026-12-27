
FREE_HOURS = 2
RATE = 9
DAILY_CAP = 20 
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4


def parking_fee(hours):
    if hours <= FREE_HOURS:
        return 0

    fee = RATE * (hours - FREE_HOURS)

    if fee > DAILY_CAP:
        fee = DAILY_CAP

    return fee
 
def is_valid_code(code):
    if len(code) < MIN_LEN:
        return False

    if len(code) > MAX_LEN:
        return False

    if "#" in code:
        return False

    return True

    """
   is that valid?
    """

def member_discount(fee, percent=10):
    if fee <= 0:
        return 0

    discount = fee * percent / 100
    return fee - discount

    """
    Calculate parkg fee.
    First two hour are free.
    """
