def series(m): 
    if m == 1 or m == 2: 
        return 1
    else: 
        return series(series(m-1)) + series(m-series(m-1))
