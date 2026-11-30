from app.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)

h = hash_password("mypass123")
print("hash:", h)
print("correct password:", verify_password("mypass123", h))
print("wrong password  :", verify_password("wrongpass", h))
print("same hash again :", hash_password("mypass123") == h)

token = create_access_token(12)
print("token:", token)
print("decoded user id :", decode_access_token(token))
print("tampered token  :", decode_access_token(token + "x"))