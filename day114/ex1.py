f = open("note.txt", "r")
lines = f.readlines()
f.close()

print("줄의 개수:", len(lines))




with open("note.txt", "r") as f:
    lines = f.readlines()

print("줄의 개수:", len(lines))