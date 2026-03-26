import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from controller.congestion_monitor import CongestionMonitor
from traffic.traffic_generator import TrafficGenerator


class Controller:

    def __init__(self):

        self.monitor=CongestionMonitor()


    def run(self):

        tg=TrafficGenerator()

        traffic=tg.generate()

        congestion,percent=self.monitor.check_congestion(traffic)

        print("Congestion points:",congestion[:10])

        print("Congestion %:",round(percent,2))


if __name__=="__main__":

    Controller().run()