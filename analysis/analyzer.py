import sys
import os
import csv
import matplotlib.pyplot as plt

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from traffic.traffic_generator import TrafficGenerator
from analysis.metrics import *


class Analyzer:

    def analyze(self):

        tg=TrafficGenerator()

        traffic=tg.generate()

        print("Throughput:",throughput(traffic))

        print("Average:",average_load(traffic))

        print("Max:",max_load(traffic))

        print("Congestion %:",congestion_rate(traffic))


        # Save CSV
        with open("traffic_log.csv","w",newline="") as f:

            writer=csv.writer(f)

            writer.writerow(["Packet","Load"])

            for i,v in enumerate(traffic):

                writer.writerow([i,v])


        print("CSV saved")


        # Graph
        plt.plot(traffic)

        plt.title("Traffic Load")

        plt.xlabel("Packets")

        plt.ylabel("Load")

        plt.show()


if __name__=="__main__":

    Analyzer().analyze()