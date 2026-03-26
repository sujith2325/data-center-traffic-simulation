from controller.congestion_monitor import CongestionMonitor

def test_congestion():

    cm = CongestionMonitor()

    traffic = [10,20,90,30,100]

    result = cm.check_congestion(traffic)

    assert result == [2,4]