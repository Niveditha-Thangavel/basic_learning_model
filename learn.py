import json

def safe_remove(lst,item):
    if item in lst:
        lst.remove(item)


def remove_duplicates(prefs):
    uniq = []
    seen = set()
    for p in prefs:
        key = p.lower()
        if key not in seen:
            uniq.append(p)
            seen.add(key)
    return uniq

username = input("Enter username: ")
password = input("Enter password: ")

with open("credentials.json", "r") as f:
    data = json.load(f)

found = False

for user in data["users"]:
    if(user["username"] == username) and (user["password"]== password):
        print("Login successful!")
        name = user["username"]
        preferences = user["preferences"]
        found = True
        break

if (not(found)):
    print("Login unsuccessful!")
    exit(0)

preferences = remove_duplicates(preferences)

str1 = input(f"Hi {name}, do you like ice cream?")
if(str1.lower() == "yes"):
    preferences.append(f"{name} likes ice cream")
else:
    preferences.append(f"{name} does not like ice cream")

str3 = input("Do you like to travel? ").lower()
words_travel = str3.split()

if any(w in ["yes", "yeah", "love", "like"] for w in words_travel):
    preferences.append(f"{name} likes to travel")
else:
    preferences.append(f"{name} does not like to travel")

str4 = input(f"{name} kind of food do you like? ").lower()

likes_spicy = any(x in str4 for x in ["spicy", "salty", "sour"])

if likes_spicy:
    safe_remove(preferences, f"{name} likes sweets")
    if f"{name} likes spicy food" not in preferences:
        preferences.append(f"{name} likes spicy food")
else:
    safe_remove(preferences,f"{name} likes spicy food")
    if f"{name} likes sweets" not in preferences:
        preferences.append(f"{name} likes sweets")

str5 = input("What is your preference in icecream flavors? ")
words2 = str5.split()

if "like" in words2 or "love" in words2:
    n = words2.index("like") if "like" in words2 else words2.index("love")
    flavor = words2[n + 1] if n + 1 < len(words2) else ""
    if flavor:
        pref = f"{name} likes {flavor} ice cream"
        if pref not in preferences:
            preferences.append(pref)

if "dislike" in words2 or "hate" in words2:
    n = words2.index("dislike") if "dislike" in words2 else words2.index("hate")
    flavor = words2[n + 1] if n + 1 < len(words2) else ""
    if flavor:
        pref = f"{name} does not like {flavor} ice cream"
        if pref not in preferences:
            preferences.append(pref)

str6 = input("Is your preference in ice cream flavors changed? ").lower()
if str6 == "yes":
    str7 = input("What is your new preference in ice cream flavors? ").lower()
    words3 = str7.split()

    if "like" in words3 or "love" in words3:
        n = words3.index("like") if "like" in words3 else words3.index("love")
        flavor = words3[n + 1] if n + 1 < len(words3) else ""
        if flavor:
            pref = f"{name} likes {flavor} ice cream"
            if pref not in preferences:
                preferences.append(pref)

    if "dislike" in words3 or "hate" in words3:
        n = words3.index("dislike") if "dislike" in words3 else words3.index("hate")
        flavor = words3[n + 1] if n + 1 < len(words3) else ""
        if flavor:
            pref = f"{name} does not like {flavor} ice cream"
            if pref not in preferences:
                preferences.append(pref)

preferences = remove_duplicates(preferences)

def remove_conflicts(preferences):
    cleaned = []
    seen = {}

    for pref in preferences:
        text = pref.lower()

        if "likes" in text:
            item = text.split("likes", 1)[1].strip()
            polarity = "like"
        elif "does not like" in text:
            item = text.split("does not like", 1)[1].strip()
            polarity = "dislike"
        else:
            cleaned.append(pref)
            continue

        # Remove earlier conflicting entries
        if item in seen:
            cleaned = [p for p in cleaned if item not in p.lower()]

        cleaned.append(pref)
        seen[item] = polarity

    return cleaned

preferences = remove_conflicts(preferences)

for user in data["users"]:
    if user["username"] == name:
        user["preferences"] = preferences
        break

with open("credentials.json", "w") as f:
    json.dump(data, f, indent=4)

print(preferences)
