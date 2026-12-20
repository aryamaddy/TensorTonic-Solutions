import math

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    dot =0.0 
    square_a=0.0
    square_b=0.0
    for i in range(len(a)):
        dot+=a[i]*b[i]
        square_a+=a[i]*a[i]
        square_b+=b[i]*b[i]
    if square_a==0 or square_b==0:
        return 0.0
    return dot/(math.sqrt(square_a)*math.sqrt(square_b))
    pass