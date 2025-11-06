print("Welcome to SMIT TechFest!")
print("Event organized by Juanjo Lacson of BTCS1")

#TASK 1 - REGISTRATION SETUP

try:
    num_participants = int(input("How many participants will register? "))
    if num_participants <= 0:
        print("Invalid Number of Participants.")
        exit()
except ValueError:
    print("Invalid Input. Enter a valid number.")
    exit()

# TASK 2 - COLLECTING PARTICIPANT INFORMATION

participants = []
for i in range(num_participants):
    participant_name = input("Enter Participant Name: ")
    participant_track = input("Enter Chosen Track: ")
    participants.append({"name": participant_name, "track": participant_track})

print("\nRegistered Participants:")
for reg, p in enumerate(participants, start=1):
    print(f"{reg}. {p['name']} - {p['track']}")

#TASK 3 - TRACK DIVERSITY REPORT (DONE)

unique_tracks = {p['track'] for p in participants}
if len(unique_tracks) < 2:
    print("\nNot enough variety in tracks")
else:
    print("\nTracks offered in this event:")
    print(", ".join(unique_tracks))

#TASK 4 - DUPLICATE NAME DETECTION (DONE)

names_seen = set()
duplicates = set()
for p in participants:
    if p['name'] in names_seen:
        duplicates.add(p['name'])
    else:
        names_seen.add(p['name'])

if duplicates:
    for name in duplicates:
        print(f"\nDuplicate name found: {name}")
else:
    print("\nNo duplicate name.")

#TASK 5 - TRACK SUMMARY REPORT (DONE)

Track_Summary = {}
for p in participants:
    Track_Summary[p['track']] = Track_Summary.get(p['track'], 0) + 1

print("\nParticipants per track:")
for track, count in Track_Summary.items():
    print(f"{track}: {count}")