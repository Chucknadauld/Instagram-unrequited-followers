import json

with open("connections/followers_and_following/following.json") as f:
    following_data = json.load(f)["relationships_following"]

with open("connections/followers_and_following/created/all_followers.json") as f:
    followers_data = json.load(f)

# Extract follower usernames as a set for fast lookup
followers_set = {person["string_list_data"][0]["value"] for person in followers_data}

# Keep full data for people who don't follow back
unrequited = [person for person in following_data if person["title"] not in followers_set]

print(f"You follow {len(following_data)} people")
print(f"{len(followers_set)} people follow you")
print(f"{len(unrequited)} don't follow you back")

with open("connections/followers_and_following/created/unrequited.json", "w") as f:
    json.dump(unrequited, f, indent=2)

print("Saved to unrequited.json")