import sys

print("=== Player Score Analytics ===")
if len(sys.argv) == 1:
    print("No scores provided. Usage:"
          " python3 ft_score_analytics.py <score1> <score2> ...")
    exit()
new_list = []

for i in sys.argv[1:]:
    try:
        new_list.append(int(i))
    except ValueError:
        print("Error: All scores must be integers.")
        exit()

total_players = len(new_list)
total_score = sum(new_list)
average_score = total_score / total_players
high_score = max(new_list)
low_score = min(new_list)
score_range = high_score - low_score
print(f"total_players: {total_players}")
print(f"Total score: {total_score}")
print(f"Average score: {average_score}")
print(f"High score: {high_score}")
print(f"Low score: {low_score}")
print(f"Score range: {score_range}")
