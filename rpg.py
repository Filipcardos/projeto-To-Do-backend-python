full_dot = '●'
empty_dot = '○'

def validate_name(name):
    if not isinstance(name, str):
        return 'The character name should be a string'
    
    if name == "":
        return 'The character should have a name'
    
    if len(name) > 10:
        return 'The character name is too long'
    
    if " " in name:
        return 'The character name should not contain spaces'

def validate_statistics(strength, intelligence, charisma):
    if (not isinstance(strength, int)) or (not isinstance(intelligence, int)) or (not isinstance(charisma, int)):
        return 'All stats should be integers'

    if (strength < 1) or (intelligence < 1) or (charisma < 1):
        return 'All stats should be no less than 1'
    
    if (strength > 4) or (intelligence > 4) or (charisma > 4):
        return 'All stats should be no more than 4'
    
    if (strength + intelligence + charisma) != 7:
        return 'The character should start with 7 points'
    

def create_character(name, strength, intelligence, charisma):

    name_error = validate_name(name)
    if name_error:
        return name_error

    stats_error = validate_statistics(strength, intelligence, charisma)
    if stats_error:
        return stats_error

    fill_strenght = full_dot * strength
    resto_strenght = 10 - strength
    unfill_strength = empty_dot * resto_strenght

    fill_intelligence = full_dot * intelligence
    resto_intelligence = 10 -intelligence
    unfill_intelligence = empty_dot * resto_intelligence

    fill_charisma = full_dot * charisma
    resto_charisma = 10 - charisma
    unfill_charisma = empty_dot * resto_charisma

    return(
        f"{name}\n"
        f"STR {fill_strenght}{unfill_strength}\n"
        f"INT {fill_intelligence}{unfill_intelligence}\n"
        f"CHA {fill_charisma}{unfill_charisma}"
    )
        

print(create_character("Mr_Kronos", 4, 2, 1))


        

