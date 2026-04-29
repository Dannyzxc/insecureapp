# SQL Injection Fix

## Vulnerable Code

query = f"SELECT * FROM users WHERE username='{name}'"

Risk:
Attacker can inject SQL. 

Example payload:
' OR 1=1 --
 
## Secure Fix

users = User.objects.filter(username=name)

Django ORM uses parameterized queries which prevent SQL injection.