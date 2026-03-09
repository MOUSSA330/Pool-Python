players = ["alice", "bob", "charlie", "diana"]
scores = [2300, 1800, 2150, 2000]
active = [True, True, True, False]

print("=== Game Analytics Dashboard ===\n")
print("=== List Comprehension Examples ===")


high_score = [a for a, b in zip(players, scores) if b >= 200]
double_score = [a * 2 for a in scores]
active_player = [a for a, b in zip(players, active) if b]

print(f"High scorers (>2000): {high_score}")
print(f"Scores doubled: {double_score}")
print(f"Active players: {active_player}\n")


print("=== Dict Comprehension Examples ===")


player_scores = {a: b for a, b in zip(players, scores)}
scor_categories = {
    'high': sum(1 for a in scores if a > 2000),
    'medium': sum(1 for a in scores if 1500 <= a <= 2000),
    'low': sum(1 for a in scores if a < 1500)
}
count_Achievement = {
    'alice': 5,
    'bob': 3,
    'charlie': 7,
}
print(f"Player scores: {player_scores}")
print(f"Score categories: {scor_categories}")
print(f"Achievement counts: {count_Achievement}\n")


print("=== Set Comprehension Examples ===")

unique_players = {a for a in players}
unique_achievements = {"first_kill", "level_10", "boss_slayer", "finish game",
                       "game over"}
regions = ["north", "east", "north", "central", "east", "north"]
new_regions = {a for a in regions}

print(f"Unique players: {unique_players}")
print(f"Unique achievements: {unique_achievements}")
print(f"Active regions: {new_regions}\n")

print("=== Combined Analysis ===")
len_player = len(players)
total_unique_achievements = len(unique_achievements)
average_score = sum(scores) / len(scores)
top_performer = max(player_scores, key=player_scores.get)
# top_per is funcking key
top_score = player_scores[top_performer]
top_achievements = count_Achievement[top_performer]


print(f"Total players: {len_player}")
print(f"Total unique achievements: {total_unique_achievements}")
print(f"Average score: {average_score}")
print(f"Top performer: {top_performer} ({top_score} points, {top_achievements}"
      f"achievements)")
