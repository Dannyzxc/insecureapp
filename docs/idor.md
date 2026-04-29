# IDOR Vulnerability Fix

## Vulnerable Code

def profile(request, user_id):
    user = User.objects.get(id=user_id)

Issue:
User ID taken directly from URL → no authorization check

Impact:
Attacker can access other users' data

Example:
/profile/2 → access another user profile

---

## Secure Fix

if request.user.id != user_id and not request.user.is_staff:
    return HttpResponseForbidden()

Fix Explanation:
• Enforced authorization check
• Restricted access to owner or admin
• Prevented unauthorized data exposure


"Never trust object references from user input. Always enforce authorization checks on every request and prefer indirect identifiers like UUIDs."


