def calculate_score(python, cpp, communication):
    total = python + cpp + communication
    average = total / 3
    return average

print("AI Resume Ranking System")

name = input("Enter Candidate Name: ")

python = int(input("Python Skill (0-10): "))
cpp = int(input("C++ Skill (0-10): "))
communication = int(input("Communication Skill (0-10): "))

score = calculate_score(python, cpp, communication)

print("\nCandidate:", name)
print("Score:", score)

if score >= 8:
    print("Rank: Excellent")
elif score >= 6:
    print("Rank: Good")
else:
    print("Rank: Needs Improvement")