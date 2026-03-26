class Topology:

    def __init__(self):
        self.switches = []
        self.hosts = []

    def create_topology(self):

        self.switches = ["S1","S2"]
        self.hosts = ["H1","H2","H3","H4"]

        print("Topology Created")
        print("Switches:",self.switches)
        print("Hosts:",self.hosts)


if __name__ == "__main__":

    topo = Topology()
    topo.create_topology()