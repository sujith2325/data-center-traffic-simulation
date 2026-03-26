from traffic.traffic_generator import TrafficGenerator

def test_generation():

    tg = TrafficGenerator()

    data = tg.generate()

    assert len(data) == 100