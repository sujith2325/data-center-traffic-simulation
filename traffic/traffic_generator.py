import sys
import os
import random
import yaml

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from traffic.workload_patterns import random_pattern


class TrafficGenerator:

    def __init__(self):

        with open("config/config.yaml") as f:

            config=yaml.safe_load(f)

        self.total_packets=config["traffic"]["packets"]


    def generate(self):

        traffic=[]

        for i in range(self.total_packets):

            traffic.append(random_pattern())

        print("Traffic Generated")

        return traffic


if __name__=="__main__":

    tg=TrafficGenerator()

    data=tg.generate()

    print("Sample:",data[:10])