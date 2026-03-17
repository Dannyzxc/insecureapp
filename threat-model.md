# Threat Model

## Application Overview

Simple Django blog app with:

- login
- create post
- comment
- search

## Assets

Important assets in the system:

- User accounts
- Blog posts
- Comments
- Database

## Actors

1. Normal user
2. Admin
3. Attacker

## Entry Points

- Login form
- Search endpoint
- Comment submission
- Post viewing

## Threats

### SQL Injection
Attackers manipulate search queries to access database data.

### XSS
Attacker injects JavaScript into comment field.

### IDOR
Users access unauthorized posts via ID manipulation.

### Brute Force
Attackers try many password combinations.

# Tools Used 
Zap
