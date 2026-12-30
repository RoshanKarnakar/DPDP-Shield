
from app.core.security import hash_password, verify_password


password = "TestPassword@123"

# Generate password hash
hashed = hash_password(password)

print("PASSWORD HASH GENERATED")
print("Hash algorithm:", hashed.split("$")[1])

# Verify correct password
print(
    "Correct password:",
    verify_password(password, hashed),
)

# Verify incorrect password
print(
    "Incorrect password:",
    verify_password("WrongPassword123", hashed),
)
