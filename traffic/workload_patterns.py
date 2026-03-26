import random

def web_traffic():

    return random.randint(10,50)


def database_traffic():

    return random.randint(40,90)


def burst_traffic():

    return random.randint(80,120)


def random_pattern():

    patterns=[web_traffic(),database_traffic(),burst_traffic()]

    return random.choice(patterns)