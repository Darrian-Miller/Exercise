import matplotlib.pyplot as plt
def make_hist (data):
    plt.hist(data,bins = 6)
    plt.title("Hours of Exercise")
    plt.show()
fhand = open('StudentExercise.csv')
next(fhand)
ls = []
for line in fhand:
    pieces = line.split(',')
    hr = pieces[0]
    if hr !='':
        ls.append(float(hr))

make_hist(ls)
