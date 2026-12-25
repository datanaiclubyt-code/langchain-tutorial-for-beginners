def monthly_payment(amount, rate, months):
    r = rate / 12 / 100
    return amount * r * (1 + r) ** months / ((1 + r) ** months - 1)


print(round(monthly_payment(500_000, 10.5, 36)))
