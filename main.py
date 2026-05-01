import random
import string

def generate_password(length=12, use_uppercase=True, use_lowercase=True, use_digits=True, use_special=True):
    """
    Generate a random password with specified criteria.
    
    Args:
        length: Password length (default: 12)
        use_uppercase: Include uppercase letters (default: True)
        use_lowercase: Include lowercase letters (default: True)
        use_digits: Include digits (default: True)
        use_special: Include special characters (default: True)
    
    Returns:
        A randomly generated password string
    """
    characters = ""
    
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_lowercase:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation
    
    if not characters:
        return ""
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


if __name__ == "__main__":
    # Generate a password with default settings
    password = generate_password()
    print(f"Generated Password: {password}")
    
    # Generate a custom password (16 characters, no special characters)
    custom_password = generate_password(length=16, use_special=False)
    print(f"Custom Password: {custom_password}")
