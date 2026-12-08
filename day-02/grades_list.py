def score_with_index(scores):
    for index, score in enumerate(scores):
        print(f"{index} : {score}")

def score_stats(scores):
    print(f"\nTotal Score is: {sum(scores)}")
    print(f"\nAverage Score is: {round(sum(scores)/len(scores), 2)}")
    print(f"\nHighest Score is: {max(scores)}")
    print(f"\nLowest Score is: {min(scores)}")

def score_greater_limit(scores, limit):
    loop_filter_list = []
    

    for score in scores:
        if score >= limit:
            loop_filter_list.append(score)

    compre_filter_list = [score for score in scores if score >= limit]

    print(f"\nNormal Loop: {loop_filter_list}")
    print(f"\nComprehensive Filter Loop: {compre_filter_list}")



if __name__ == "__main__":
    scores = [72, 85, 90, 64, 98, 55]
    score_with_index(scores)
    score_stats(scores)
    score_greater_limit(scores, 70)