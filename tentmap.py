def generate_tent_map(x0=0.4, mu=1.99, n=50):
    x = x0
    values = []
    
    for i in range(n):
        values.append(x)
        if x < 0.5:
            x = mu * x
        else:
            x = mu * (1 - x)
            
    return values