
scores = []

for i in range(1,6):
    score = int(input(f"Enter Quiz {i} score: "))
    scores.append(score)


length = len(scores)
total = sum(scores)
average = total / length
max1 = max(scores)
min1 = min(scores)
up = sorted(scores)
down = sorted(scores,reverse=True)


print("===== QUIZ SCORE REPORT =====")
print(f"Quiz Scores : {scores}")
print(f"Number Of Quizes : {length}")
print(f"Total Score : {total}")
print(f"Average Score : {average:.2f}")
print(f"Highest Score : {max1}")
print(f"Lowest Score : {min1}")
print(f"Ascending : {up}")
print(f"Descending : {down}")
print(f"Original Scores: {scores}")





















