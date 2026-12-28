from math import comb
def pass_at_k(tries, correct, k):
   total=comb(tries,k)
   wrong=comb(tries-correct,k)
   return 1-wrong/total
pass
