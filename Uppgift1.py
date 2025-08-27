def calculate_monthly_payment(principal, annual_rate, years):
    monthly_rate = annual_rate / 100 / 12 #månads ränta i procent
    payment = (principal * (monthly_rate)) / (1 - (1 + monthly_rate) ** (-years*12)) #månadsbetalning formel
    return payment


principal = float(input("lånebellop: "))
annual_rate = float(input("årsränta: "))
years = int(input("Antal år: "))
payment = calculate_monthly_payment(principal, annual_rate, years)
print(f"månads betalning blir : {payment}")

