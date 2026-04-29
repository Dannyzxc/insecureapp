Vulnerability: Reflected XSS

Payload:
<script>alert(1)</script>

Fix:
• Removed unsafe rendering
• Sanitized user input
• Used Django autoescaping