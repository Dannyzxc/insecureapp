#### Password Hashing


Problem:
Passwords stored in plaintext

Risk:
Database leak → full credential exposure

Fix:
Used Django's set_password() which applies PBKDF2 hashing with salt

Impact:
• Passwords not stored in readable format
• Strong resistance to brute-force attacks
• Industry-standard security implemented



Django automatically hashes passwords.

Never do this:

# user.password = password

Correct:

# user.set_password(password)
# user.save()

Django uses:

PBKDF2 + SHA256

You can verify in DB:

pbkdf2_sha256$600000$...



This is one of the **most critical security concepts** — and, many developers underestimate it.


---

# 🔥 What happens if you DON’T hash passwords?

### ❌ Bad code

```python
user.password = password
user.save()
```

### 🚨 Result in database:

```
password = "admin123"
```

If your database is leaked:

* Attacker instantly knows all passwords
* Users often reuse passwords → attacker can access Gmail, banking, etc.

👉 This turns a small breach into a **mass compromise**

---

# ✅ What hashing does

When you do:

```python
user.set_password(password)
```

Django stores:

```
pbkdf2_sha256$600000$randomsalt$hashedvalue
```

NOT the actual password.

---

# 🔐 Why this is important (core reasons)

## 1️⃣ Password is NEVER stored directly

Even if attacker gets DB:

```
admin123 ❌
pbkdf2_sha256$600000$abc123$XyZ... ✅
```

They can’t directly read it.

---

## 2️⃣ One-way function (irreversible)

Hashing is NOT encryption.

👉 You cannot do:

```
hash → original password
```

Only:

```
password → hash
```

---

## 3️⃣ Salt protects against rainbow table attacks

Each password gets a **random salt**:

```
password + salt → hash
```

So even if two users have same password:

```
user1 → hash1
user2 → hash2
```

👉 Attacker cannot use precomputed tables

---

## 4️⃣ PBKDF2 makes brute force slow

Django uses:

```
PBKDF2 + SHA256 + 600,000 iterations
```

Meaning:

* Hashing is intentionally **slow**
* Attackers cannot try billions of guesses quickly

---

# ⚠️ Real-world impact

If you DON’T hash:

👉 Breach = instant disaster

If you DO hash:

👉 Breach = attacker must:

* brute force each password
* spend time/resources
* often fail

---

# 🔎 Simple analogy

* Plain password → like storing ATM PIN on paper
* Hashed password → like storing fingerprint of the PIN

You can verify it, but not read it.

---

# 🧪 How login works with hashing

User logs in:

```python
user = authenticate(username, password)
```

Behind the scenes:

1. Take entered password
2. Hash it with stored salt
3. Compare with stored hash

👉 If match → login success

---

# 🚨 DevSecOps perspective

Password hashing protects against:

* Database leaks
* Insider threats
* Backup exposure
* Misconfigured servers

---

# ❗ Common beginner mistakes (important)

### ❌ Manually hashing incorrectly

```python
import hashlib
hashlib.sha256(password.encode()).hexdigest()
```

👉 NOT secure (too fast, no salt)

---

### ❌ Storing passwords in logs

```python
print(password)
```

👉 Huge security risk

---

### ❌ Using weak algorithms

Avoid:

* MD5
* SHA1

---

# ✅ Why Django’s method is good

Django uses:

* PBKDF2 (slow, secure)
* Salt (random)
* Configurable iterations
* Upgradable hash system

---

# 🧠 Interview answer (very important)

If asked:

> “Why is password hashing important?”

Answer:

> “Password hashing ensures that even if the database is compromised, attackers cannot directly retrieve user passwords. Using salted and slow hashing algorithms like PBKDF2 protects against rainbow table attacks and brute-force attempts.”
