def verificar_price(price):
    if (not isinstance(price, int)) and (not isinstance(price, float)):
        return 'The price should be a number'
    if price <= 0:
        return 'The price should be greater than 0'

def verificar_discount(discount):
    if (not isinstance(discount, int)) and (not isinstance(discount, float)):
        return 'The discount should be a number'
    if (not discount <= 0) or (discount > 100):
        return 'The discount should be between 0 and 100'

def apply_discount(price, discount):
    
    check_price = verificar_price(price)
    if check_price:
        return check_price
    
    check_discount = verificar_discount(discount)
    if check_discount:
        return check_discount
    
    desconto = price * (discount / 100)
    preco_final = price - desconto
    return preco_final

print(apply_discount(50, 0))