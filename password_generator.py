def generate_password(min_length=8, max_length=16, use_uppercase=True, use_lowercase=True, use_digits=True, use_special=True):
    import random
    import string

    if min_length<1 or max_length<min_length:
        raise ValueError("Invalid length parameters")

    character_pool=""

    if use_uppercase:
        character_pool+=string.ascii_uppercase
    if use_lowercase:
        character_pool+=string.ascii_lowercase
    if use_digits:
        character_pool+=string.digits
    if use_special:
        character_pool+=string.punctuation
    if not character_pool:
        raise ValueError("At least one character type must be selected")

    password_length=random.randint(min_length,max_length)
    password="".join(random.choice(character_pool) for _ in range(password_length))
    return password

if __name__=="__main__":
    print(generate_password())
    