import jwt
import time
import hashlib

def create_token(payload, secret_key, algorithm='HS256'):
    return jwt.encode(payload, secret_key, algorithm=algorithm)

def verify_token(token, secret_key, algorithm='HS256'):
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])
        return payload
    except jwt.ExpiredSignatureError:
        return 'Token has expired'
    except jwt.InvalidTokenError:
        return 'Invalid token'

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

secret_key = 'my_secret_key'
password = 'my_password'
hashed_password = hash_password(password)

payload = {
    'username': 'john_doe',
    'password': hashed_password,
    'exp': int(time.time()) + 60 * 60 * 24
}

token = create_token(payload, secret_key)
print(token)

verified_payload = verify_token(token, secret_key)
print(verified_payload)