import difflib

variants = {
    "iron man": "iron man",
    "ironman": "iron man",
    "ironmen": "iron man",
    "tony": "iron man",
    "captain america": "captain america",
    "captain": "captain america",
    "cap": "captain america",
    "steve": "captain america",
}

ans = input("Do you like Iron Man or Captain America?: ").strip().lower()

# Step 1: Direct match against known variants/shortcuts
hero = variants.get(ans)

# Step 2: If no exact variant matched, try fuzzy matching against all variants
if hero is None:
    matches = difflib.get_close_matches(ans, variants.keys(), n=1, cutoff=0.6)
    if matches:
        hero = variants[matches[0]]

# Step 3: Output result
if hero == "iron man":
    print("I love you 3000")
elif hero == "captain america":
    print("I can do this all day")
else:
    print("Invalid choice")