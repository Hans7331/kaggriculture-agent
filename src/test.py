from kaggle_environments import make
import statistics

OPPONENTS = ["random", "pass", "starter"]
GAMES = 5

def run_games(opponent, n=GAMES):
    scores = []
    for _ in range(n):
        env = make("kaggriculture", configuration={"episodeSteps": 720})
        env.run(["src/main.py", opponent])
        final = env.steps[-1]
        my_score = final[0].reward
        opp_score = final[1].reward
        scores.append((my_score, opp_score))
    return scores

for opp in OPPONENTS:
    results = run_games(opp)
    my_scores = [r[0] for r in results]
    opp_scores = [r[1] for r in results]
    my_avg = statistics.mean(my_scores)
    opp_avg = statistics.mean(opp_scores)
    wins = sum(1 for m, o in results if m > o)

    print(f"vs {opp:8s} | avg {my_avg:.0f} vs {opp_avg:.0f} | wins {wins}/{len(results)}")
