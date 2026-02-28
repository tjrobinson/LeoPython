def plot_quadratic(a, b, c, values):
    for x in range(-values, values, 1):
        y = (a*x*x) + (b*x) + (c*x)
        print((y, 0, 0))

plot_quadratic(1, 0, -10, 1000)
