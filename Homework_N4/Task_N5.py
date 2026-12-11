

import random
import math


def estimate_pi(n):
    counter = 0

    for _ in range(n):
        # შემთხვევითი წერტილი ერთეულოვან კვადრატში (0-დან 1-მდე)
        a = random.random()
        b = random.random()

        # თუ წერტილამდე მანძილი კოორდინატების სათავიდან <= 1,
        # ე'ი წერტილი მეოთხედ წრეწირის შიგნით მოხვდა
        if math.sqrt(a ** 2 + b ** 2) <= 1:
            counter += 1

    print(f"n = {n}: {4 * counter / n}")


for n in [10, 1000, 100000, 10000000]:
    estimate_pi(n)

