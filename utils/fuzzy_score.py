from fuzzywuzzy import fuzz

def get_fuzzy_score(original, summary):

    return fuzz.ratio(original, summary)