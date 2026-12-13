#input () always same user typing  as text (string),
#so we warp it in float() to convert it  to a decimal number !
usd= float(input("Eenter amount in USD:"))
rate = 135.50
npr = usd*rate

print(f"{usd} USD is equal to Rs. {npr:.2f} NPR")