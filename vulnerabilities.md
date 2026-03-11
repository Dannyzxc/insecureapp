# Vulnerabilities Found

## 1. SQL Injection

Location:
blog/views.py

Vulnerable Code:

cursor.execute(f"SELECT * FROM blog_post WHERE title LIKE '%{query}%'")

Impact:

Attacker can execute arbitrary SQL queries.

Example Attack:

?q=' OR 1=1--

Fix:

Use parameterized queries.

cursor.execute(
    "SELECT * FROM blog_post WHERE title LIKE %s",
    [query]
)


Endpoint:
/search/

Example Attack:
?q=' OR 1=1--

Impact:
Attacker can retrieve all database records.

---

## 2. IDOR

Endpoint:
/post/<id>

Example Attack:
/post/1
/post/2

Impact:
Users can access unauthorized resources.

---

## 3. XSS

Endpoint:
/comment/

Payload:
<script>alert('xss')</script>

Impact:
Attacker can execute JavaScript in user browser.

usage -
http://127.0.0.1:8000/comment/?text=hello
http://127.0.0.1:8000/comment/?text=<script>alert('xss')</script>



## 4. Broken Authentication

Endpoint:
/login/

Description:
The login endpoint does not implement rate limiting or account lockout.

Impact:
Attackers can perform unlimited brute force attempts to guess passwords.

Example Attack:
Automated script sending thousands of login attempts.

Fix:
Implement rate limiting and account lockout mechanisms.