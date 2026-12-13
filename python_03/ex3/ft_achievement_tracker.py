import random

achievements = ["Crafting Genius",
                "Strategist",
                "World Savior",
                "Speed Runner",
                "Survivor",
                "Master Explorer",
                "Treasure Hunter",
                "Unstoppable",
                "First Steps",
                "Collector Supreme",
                "Untouchable",
                "Sharp Mind",
                "Boss Slayer",
                "Hidden Path Finder"]


def gen_player_achievements() -> set[str]:
    rand_achs = set(random.sample(achievements, random.randint(4, 8)))
    return rand_achs


print("=== Achievement Tracker System ===\n")
p_alice = gen_player_achievements()
p_bob = gen_player_achievements()
p_charlie = gen_player_achievements()
p_dylan = gen_player_achievements()

print(f"Player Alice: {p_alice}")
print(f"Player Bob: {p_bob}")
print(f"Player Charlie: {p_charlie}")
print(f"Player Dylan: {p_dylan}\n")

common_achs = p_alice.intersection(p_bob, p_charlie, p_dylan)
distinct_achs = p_alice.union(p_bob, p_charlie, p_dylan)
print(f"All distinct achievements: {distinct_achs}\n")

print(f"Common achievements: {common_achs}\n")
print(f"Only Alice has: {(p_alice.difference(p_bob, p_charlie, p_dylan))}")
print(f"Only Bob has: {(p_bob.difference(p_alice, p_charlie, p_dylan))}")
print(f"Only Charlie has: {(p_charlie.difference(p_bob, p_alice, p_dylan))}")
print(f"Only Dylan has: {(p_dylan.difference(p_bob, p_charlie, p_alice))}\n")

print(f"Alice is missing: {set(achievements).difference(p_alice)}")
print(f"Bob is missing: {set(achievements).difference(p_bob)}")
print(f"Charlie is missing: {set(achievements).difference(p_charlie)}")
print(f"Dylan is missing: {set(achievements).difference(p_dylan)}")
