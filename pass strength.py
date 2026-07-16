def password_length(password):
    rule_set = 0
    characters = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '=', '|', '?', '~']
    
    # Rule 1: Length
    if len(password) >= 8:
        rule_set += 1
    
    # Rule 2: Uppercase
    for i in password:
        if i.isupper():
            rule_set += 1
            break
    
    # Rule 3: Lowercase
    for x in password:
        if x.islower():
            rule_set += 1
            break
    
    # Rule 4: Digit
    for y in password:
        if y.isdigit():
            rule_set += 1
            break
    
    # Rule 5: Special character
    for z in password:
        if z in characters:
            rule_set += 1
            break
    
    # Determine strength
    if rule_set == 0 or rule_set == 1:
        return "very weak"
    elif rule_set == 2 or rule_set == 3:
        return "weak"
    elif rule_set == 4:
        return "strong"
    elif rule_set == 5:
        return "very strong"

# Test it
print(password_length("hello"))        # very weak
print(password_length("Hello"))        # weak
print(password_length("Hello1"))       # weak
print(password_length("Hello123"))     # very strong
print(password_length("HELLO123"))     # strong
print(password_length("hello123"))     # strong