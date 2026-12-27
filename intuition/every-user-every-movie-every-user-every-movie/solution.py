def all_scores(movies, tastes):
    result = []

    for movie in movies:
        row = []

        for person in range(len(tastes[0])):
            score = 0

            for genre in range(len(movie)):
                score += movie[genre] * tastes[genre][person]

            row.append(score)

        result.append(row)

    return result