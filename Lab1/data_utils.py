import math


def mean(list):
    return sum(list) / len(list)


def max_value(list):
    return max(list)


def min_value(list):
    return min(list)


def range(list):
    return max_value(list) - min_value(list)


def SD(list):
    mean_val = mean(list)
    sum_sq_diff = 0
    for i in range(len(list)):
        diff = mean_val - list[i]
        sum_sq_diff += diff**2
    stand_div = math.sqrt(sum_sq_diff / len(list))
    return stand_div
