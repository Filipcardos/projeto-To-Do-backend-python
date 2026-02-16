VAT = 25
calculatedVAT = (1 + VAT / 100)

netPriceOfShoes = 100
netPriceOfTV = 2000
netPriceOfXbox = 400

grossPriceOfShoes = netPriceOfShoes * calculatedVAT
grossPriceOfTV = netPriceOfTV * calculatedVAT
grossPriceOfXbox = netPriceOfXbox * calculatedVAT

print(grossPriceOfShoes)
print(grossPriceOfTV)
print(grossPriceOfXbox)

