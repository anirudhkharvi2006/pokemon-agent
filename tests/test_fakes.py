class FakeMon:
    def __init__(self, spe):
        self.base_stats = {'spe': spe}


def est_speed(mon):
    b = mon.base_stats['spe']
    return (2*b + 31)*50/100 + 5

def test_faster_base_gives_faster_estimate():
    assert est_speed(FakeMon(100)) > est_speed(FakeMon(30))
