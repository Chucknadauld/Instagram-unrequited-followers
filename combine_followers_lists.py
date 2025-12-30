import json
import glob

all_followers = []

for filepath in glob.glob("connections/followers_and_following/followers_*.json"):
    with open(filepath) as f:
        all_followers.extend(json.load(f))

with open("connections/followers_and_following/created/all_followers.json", "w") as f:
    json.dump(all_followers, f)

# print(f"Total entries: {len(all_followers)}")