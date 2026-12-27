def match(taste, movie):
    score=0
    for i in range(len(taste)):
        score+=taste[i]*movie[i]
    return score
    pass
