from delivery import delivery_days, express_fee, standard_fee


def test_light_parcel():
    assert standard_fee(2) == 4


def test_heavy_parcel():
    assert standard_fee(8) == 9


def test_light_express():
    assert express_fee(2) == 8


def test_heavy_express():
    assert express_fee(8) == 21


def test_express_arrives_next_day():
    assert delivery_days(True) == 1
