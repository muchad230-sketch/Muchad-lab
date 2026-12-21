import getpass

password = getpass.getpass("Andika password yo kugerageza: ")
score = 0
reasons = []

if len(password) >= 12:
    score += 1
else:
    reasons.append("Irabanza kuba nibura inyuguti 12")

if any(c.isupper() for c in password):
    score += 1
else:
    reasons.append("Ongeramo inyuguti nkuru A-Z")

if any(c.islower() for c in password):
    score += 1
else:
    reasons.append("Ongeramo inyuguti nto a-z")

if any(c.isdigit() for c in password):
    score += 1
else:
    reasons.append("Ongeramo nimero 0-9")

if any(not c.isalnum() for c in password):
    score += 1
else:
    reasons.append("Ongeramo ikimenyetso nka ! @ #")

print("Score:", score, "/ 5")
if score == 5:
    print("Password ikomeye")
elif score >= 3:
    print("Password iraringaniye")
else:
    print("Password idakomeye")

for reason in reasons:
    print("-", reason)
