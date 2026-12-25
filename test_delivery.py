from delivery import standard_fee


def test_light_parcel():
    assert standard_fee(2) == 4


def test_heavy_parcel():
    assert standard_fee(8) == 9
