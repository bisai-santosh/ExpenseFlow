from app.core.security import password_hash, verify_password

passs = 'santosh'

hashed = password_hash(passs)

print('hashed:', hashed)
print('correct password:', verify_password(passs, hashed))
print('wrong password:', verify_password('avbc', hashed))