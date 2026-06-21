def evaluate_rankings(ranked_list, relevant_candidates):

    correct = 0
    total = len(relevant_candidates)

    for i, (name, _) in enumerate(ranked_list[:total]):

        if name in relevant_candidates:
            correct += 1

    accuracy = (correct / total) * 100

    return round(accuracy, 2)