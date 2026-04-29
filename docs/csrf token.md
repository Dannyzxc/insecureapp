CSRF Protection

Django protects forms using CSRF tokens.

Template must contain:

<form method="POST">
    {% csrf_token %}  ---- template must contain this for csrf_token

Demonstration for Portfolio

Create example attack.

Without token:

POST /transfer

Fails with:

403 CSRF verification failed

#### why CSRF Token ####

CSRF tokens solve a very specific problem:

**They stop other websites from performing actions on behalf of your logged-in user.**

---

# 🔥 The core problem (CSRF attack)

You’re logged into your Django app:

```
bank.com
```

Your browser has a session cookie:

```id="wzy9x1"
sessionid=abc123
```

---

## 🚨 Attacker trick

You visit a malicious site:

```
evil.com
```

That page secretly sends a request:

```html
<form action="https://bank.com/transfer" method="POST">
    <input type="hidden" name="amount" value="10000">
</form>

<script>
    document.forms[0].submit();
</script>
```

---

## 😱 What happens?

Your browser automatically includes cookies:

```id="x9p3f6"
POST /transfer
Cookie: sessionid=abc123
```

👉 Server thinks:

> “This is a valid logged-in user”

👉 Money gets transferred.

---

# 🛡️ How CSRF token fixes this

Django adds a **secret token** to your form:

```html
<form method="POST">
    {% csrf_token %}
```

This becomes:

```id="u2y9rk"
<input type="hidden" name="csrfmiddlewaretoken" value="random_secure_token">
```

---

## ✅ On request

Your app receives:

```id="3zq7dl"
POST /transfer
Cookie: sessionid=abc123
csrfmiddlewaretoken=random_secure_token
```

Server checks:

* Is token valid?
* Does it match the user session?

👉 If YES → allow
👉 If NO → ❌ reject

---

## 🚨 Why attacker fails

On `evil.com`, attacker **cannot get this token**.

So request becomes:

```id="f3z2h1"
POST /transfer
Cookie: sessionid=abc123
(no csrf token)
```

👉 Django returns:

```
403 CSRF verification failed
```

---

# 🔐 Why CSRF tokens are important

## 1️⃣ Cookies are automatic (dangerous)

Browsers send cookies **without asking**.

CSRF token adds:

> “proof that request came from your site”

---

## 2️⃣ Prevents unauthorized actions

Stops:

* Money transfer
* Password change
* Email update
* Account deletion

---

## 3️⃣ Protects authenticated users

CSRF attacks only work when:

* User is logged in
* Browser auto-sends cookies

👉 Which is very common

---

# 🧠 Simple analogy

* Session cookie = ID card
* CSRF token = secret handshake

Even if attacker steals ID:

> they don’t know the handshake

---

# ⚙️ How Django handles it

Django uses:

```python id="mbqg27"
'django.middleware.csrf.CsrfViewMiddleware'
```

---

## You just need:

### In HTML:

```html
{% csrf_token %}
```

---

## For APIs (AJAX):

Send header:

```javascript
X-CSRFToken: token
```

---

# 🚨 Common mistakes

## ❌ Disabling CSRF

```python id="n3d7qx"
@csrf_exempt
```

👉 Only use for:

* public APIs
* webhooks

---

## ❌ Forgetting token in forms

→ Leads to 403 errors OR insecure bypass attempts

---

# 🧪 How to test (DevSecOps mindset)

Try:

```bash
curl -X POST http://127.0.0.1:8000/transfer
```

👉 You should get:

```
403 Forbidden
```

That means:

> CSRF protection is working

---

# 🧠 Interview answer

If asked:

> “Why are CSRF tokens needed?”

Answer:

> “Because browsers automatically include cookies in requests, CSRF tokens ensure that state-changing requests originate from the trusted application and not from malicious external sites.”

---
Problem:
CSRF allows attackers to perform actions using victim’s session

Fix:
Implemented Django CSRF protection using tokens

Impact:
• Prevents unauthorized POST requests
• Ensures request authenticity
• Protects logged-in users