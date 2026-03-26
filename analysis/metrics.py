def throughput(traffic):

    return sum(traffic)


def average_load(traffic):

    return sum(traffic)/len(traffic)


def max_load(traffic):

    return max(traffic)


def congestion_rate(traffic,threshold=70):

    count=0

    for i in traffic:

        if i>threshold:

            count+=1

    return (count/len(traffic))*100