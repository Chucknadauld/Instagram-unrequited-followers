import json

with open("connections/followers_and_following/created/unrequited.json") as f:
    unrequited = json.load(f)

usernames = [person["title"] for person in unrequited]
print(json.dumps(usernames))