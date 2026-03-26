class CongestionMonitor:

    def __init__(self):

        self.threshold=70


    def check_congestion(self,traffic):

        congestion=[]

        for i,value in enumerate(traffic):

            if value>self.threshold:

                congestion.append(i)

        percentage=(len(congestion)/len(traffic))*100

        return congestion,percentage