justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"] 

print(len(justice_league))

justice_league.extend(["Batgirl" ,"Nightwing"])
print(justice_league)

justice_league.insert(0,justice_league.pop(2))

print(justice_league)

justice_league.insert(3,justice_league.pop(1))
print(justice_league)

justice_league.clear()
print(justice_league)

justice_league.extend(["Superman","Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"])

print(justice_league)

justice_league.sort()

print(justice_league)

