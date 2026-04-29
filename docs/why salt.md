Salt ensures:
• Same passwords produce different hashes
• Prevents rainbow table attacks
• Adds randomness to hashing process


Without salt:

One crack → many accounts broken

With salt:

Each password must be cracked individually


Good — this is a **core concept** and once you understand it, password security will make complete sense.

---

A **salt** is a **random value added to a password before hashing**.

---

## 🔍 Basic idea

Instead of hashing just the password:

```id="8w4jlp"
hash = hash(password)
```

We do:

```id="7x0b6n"
hash = hash(password + salt)
```

---

# 🔥 Why salt is needed

## ❌ Problem without salt

Two users:

```id="4o8e9n"
User1 password = admin123
User2 password = admin123
```

Hashes:

```id="q5v7xz"
hash1 = xyz
hash2 = xyz
```

👉 Same password = same hash

---

### 🚨 Attacker advantage

Attacker sees:

```id="v0g4dp"
xyz → admin123
```

Now they instantly know **all users with that hash** use the same password.

---

## ✅ With salt

Now:

```id="bnhp6y"
User1 → salt = abc
User2 → salt = xyz
```

Hashes:

```id="n9u3jd"
hash1 = hash(admin123 + abc)
hash2 = hash(admin123 + xyz)
```

👉 Results:

```id="lw3q7f"
hash1 ≠ hash2
```

---

# 🧠 Key benefit

Even if passwords are same:

> hashes are ALWAYS different

---

# 🚨 Prevents Rainbow Table Attacks

### What is that?

Attackers precompute:

```id="3v7k2l"
admin123 → xyz
password → abc
123456 → def
```

This is called a **rainbow table**.

---

## Without salt

Attacker:

```id="v7dx8i"
xyz → admin123
```

👉 instant crack

---

## With salt

Now hash is:

```id="6q3mcp"
hash(admin123 + random_salt)
```

👉 Rainbow tables become useless

---

# 🔐 How Django uses salt

When you do:

```python id="h0dq6x"
user.set_password("admin123")
```

Stored value:

```id="sz1o9q"
pbkdf2_sha256$600000$randomsalt$hashedvalue
```

Breakdown:

```
algorithm $ iterations $ salt $ hash
```

---

# 🧪 Simple analogy

Think of salt like:

👉 Adding a secret ingredient to a recipe

Even if 2 people use same base recipe:

* final dish tastes different

---

# ⚠️ Important points

## 1️⃣ Salt is NOT secret

It is stored in DB.

👉 That’s okay.

Security comes from:

* randomness
* uniqueness

---

## 2️⃣ Salt is UNIQUE per user

Each password gets its own salt.

---

## 3️⃣ Salt ≠ Pepper

* Salt → stored with hash
* Pepper → secret value stored separately (advanced concept)

---

# 🔥 DevSecOps perspective

Salt protects against:

* Mass password cracking
* Database leaks
* Precomputed attack tables

---

# 🧠 Interview answer

If asked:

> “What is salt in password hashing?”

Answer:

> “Salt is a random value added to a password before hashing to ensure that even identical passwords produce different hashes, preventing attacks like rainbow tables.”
