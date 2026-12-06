# next lib
#Note: if overrides are larger than the min or smaller than max within the list, they will be ignored.
#They only work for making the graph smaller or zoomed out, so min override must be smaller than the min in list and larger than max for max
import matplotlib.pyplot as plt
import numpy as np

# import sklearn
# from sklearn.linear_model import LinearRegression as lr 


#note
def graph(xlist=None, ylist=None, color=None, show=None, showAxes=None, showXaxis=None, showYaxis=None, fitToscreen=None, fitXtoScreen=None, fitYtoScreen=None, givenXMIN=None, givenXMAX=None, givenYMIN=None, givenYMAX=None, xlabel=None, ylabel=None, titlelabel=None, superTitlelabel=None, functionLabel=None, showLegend=None, ignoreAxesLabelling=None, scatter = True, skLinearRegression = None): #this doesn't need a parametric version as it supports custom x and y values
    #(it does not generate values, so yeah. Pretty self-explanatory)
    #givenYMIN and givenYMAX are there so you can calculate the max and min y-axis values beforehand so it doesn't get overwritten

    #padding out lists and list data checks
    if (xlist is None) and (ylist is None):
        print("Both lists (x list and y list) are None")
        xlist, ylist = [], []
        for carrier in range(100):
            xlist.append(carrier)
            ylist.append(carrier)
    if (xlist is None):
        xlist = []
        print("x list is None")
        for carrier in range(10):
            xlist.append(carrier)
    if (ylist is None):
        ylist = []
        print("y list is None")
        for carrier in range(10):
            ylist.append(carrier)
    if len(xlist) == 0:
        print("xlist is empty")
        for carrier in range(10):
            xlist.append(carrier)
    if len(ylist) == 0:
        print("ylist is empty")
        for carrier in range(10):
            ylist.append(carrier)
    if len(xlist) != len(ylist):
        print("Error: imbalanced lists. Pass two equally-sized arrays for x and y. Will pad out list (temporary fix)")
        if len(xlist) < len(ylist):#pad out the list
            for carrier in range(len(ylist)-len(xlist)):
                xlist.append(10)
        else:
            for carrier in range(len(xlist)-len(ylist)):
                ylist.append(20)
    #end of padding (now we can calc the mins and maxes and save(cache is the wrong word) the values in a variable (so in RAM))

#note: this line here makes xrangeauto and yrangeauto functions redundant, as we already precompute the minima and maxima limits. This means
#we can just use the same var names in code and just treat it the same. reduces number of if statements (for the fit to screen section)
    #get default mins and maxes for x and y axes
    min_x, max_x, min_y, max_y = min(xlist), max(xlist), min(ylist), max(ylist)

    #overrides from user
    #update lims (we don't know if graph is called or if generate was called, generate has checks for lims in itself. But if it is called by graph() then we have to check, so check either way as )
    if givenYMIN is not None:
        if givenYMIN < min_y:
            min_y = givenYMIN
    if givenYMAX is not None:
        if givenYMAX > max_y:
            max_y = givenYMAX

    if givenXMIN is not None:
        if givenXMIN < min_x:
            min_x = givenXMIN
    if givenXMAX is not None:
        if givenXMAX > max_x:
            max_x = givenXMAX

    #axes showing
    if showXaxis or showAxes:
        x_axis(min_x, max_x)
    if showYaxis or showAxes:
        y_axis(min_y, max_y)

    #fit to screen (limits)
    #if this is false, then on some monitor resolutions, the graph will be too zoomed in, especially if data is on higher order magnitudes
    #for exmaple: 10^4 or 10^3
    #rediscovered these lines actually do something (this affects the view of the graph, so how zoomed in or out it is)
    #if no lims are set, the graph will be at max zoom, while still keeping all points within view port. Very useful rediscovery
    if min_y != max_y and (fitYtoScreen or fitToscreen):
        yrange(min_y, max_y)
        # yrangeauto(ylist) #automatically finds smallest and largest vals instead of manual passing, but does not allow overriding using givenYMAX and givenYMIN
        #(already done min and max in here anyway so it's not needed imo, but there anyway)
    if min_x != max_x and (fitXtoScreen or fitToscreen):
        xrange(min_x, max_x)
        # xrangeauto(xlist) #no override is given for this. Only givenYMIN and givenYMAX for overriding. Will not add it in. Overriding needs to

    #convert to numpy array
    xcoords = np.array(xlist)
    ycoords = np.array(ylist)


    #needed in plotData(), and plotData() can be called before the other labelling checks, as they don't have any impact on plotData() (plt.plot() in reality)
    if color is None:
        color = "red"
    if functionLabel is None:
        if ignoreAxesLabelling:
            pass
        else:
            functionLabel = "f(x)"

#note
    #data is plotted here
    plotData(xcoords, ycoords, color, functionLabel, scatter)#call formatLegend() in here?
    if showLegend:
        formatLegend()

    if ylabel is not None:
        labelYaxis(ylabel)
    if xlabel is not None:
        labelXaxis(xlabel)
    if titlelabel is not None:
        labelTitle(titlelabel)
    if superTitlelabel is not None:
        superTitle(superTitlelabel)



    # if skLinearRegression == True:
    #     pass


    #last line, should be anyway afaik maybe, maybe not. But I think you can't edit a plot after showing, or it's bad practice imo anyway
    if show:
        show()

#update to main
def plotData(xcoords, ycoords, color="red", functionLabel="Unnamed Function y=f(x)", scatter = False):#default names are better than None imo
    if scatter:
        plt.scatter(xcoords, ycoords, color=color, label=functionLabel)
    else:
        plt.plot(xcoords, ycoords, color=color, label=functionLabel)

def labelXaxis(string):
    plt.xlabel(string)

def labelYaxis(string):
    plt.ylabel(string)

def labelTitle(string):
    plt.title(string)

def superTitle(string):
    plt.suptitle(string)

def formatLegend():
    plt.legend()

def show():
    plt.show()

def scatter(x, y, color="orange", label="Unnamed Scatter"):
    plt.scatter(x, y, color=color, label=label)

def pause(time=0):
    plt.pause(time)

def grid(show=True):
    plt.grid(show)

def newSubplotGrid(rows, columns):
    fig, axes = plt.subplots(rows, columns)
    return fig, axes

#no err handling yet
def addToSubplotGrid(fig, axes, rowIndex, columnIndex, xlist=None, ylist=None, title=None):
    # return fig.add_subplot(axes, subplot_num)
    # #need to figure out some error handling for this one below
    # padding out lists and list data checks
    if (xlist is None) and (ylist is None):
        print("Both lists (x list and y list) are None")
        xlist, ylist = [], []
        for carrier in range(100):
            xlist.append(carrier)
            ylist.append(carrier)
    if (xlist is None):
        xlist = []
        print("x list is None")
        for carrier in range(10):
            xlist.append(carrier)
    if (ylist is None):
        ylist = []
        print("y list is None")
        for carrier in range(10):
            ylist.append(carrier)
    if len(xlist) == 0:
        print("xlist is empty")
        for carrier in range(10):
            xlist.append(carrier)
    if len(ylist) == 0:
        print("ylist is empty")
        for carrier in range(10):
            ylist.append(carrier)
    if len(xlist) != len(ylist):
        print("Error: imbalanced lists. Pass two equally-sized arrays for x and y. Will pad out list (temporary fix)")
        if len(xlist) < len(ylist):  # pad out the list
            for carrier in range(len(ylist) - len(xlist)):
                xlist.append(10)
        else:
            for carrier in range(len(xlist) - len(ylist)):
                ylist.append(20)
    # end of padding (now we can calc the mins and maxes and save(cache is the wrong word) the values in a variable (so in RAM))
    axes[rowIndex, columnIndex].plot(xlist, ylist)
    if title is not None:
        setTitleSubplotGrid(fig, axes, rowIndex, columnIndex, title)
    return fig, axes

def setTitleSubplotGrid(fig, axes, rowIndex, columnIndex, title=None):
    axes[rowIndex, columnIndex].set_title(title)
    return fig, axes

def defaultCreateSubplot(x, y, subplot_num=1):
    # return plt.subplot(x, y, subplot_num)
    # quick copy paste snippet of usage
    # Create a 2x2 grid of subplots
    fig, axes = plt.subplots(2, 2) #returnSubplotGrid()

    # Plot data on each subplot
    x = np.linspace(0, 10, 100) #just generating some points, so 1 to 10, with 100 points spaced equidistant from
    # each other

    # addToSubplotGrid()
    axes[0, 0].plot(x, np.sin(x))
    axes[0, 0].set_title("Sine Wave")

    axes[0, 1].plot(x, np.cos(x))
    axes[0, 1].set_title("Cosine Wave")

    axes[1, 0].plot(x, np.tan(x))
    axes[1, 0].set_title("Tangent Wave")

    axes[1, 1].plot(x, np.exp(-x))
    axes[1, 1].set_title("Exponential Decay")

    # Adjust layout and display
    plt.tight_layout()
    plt.show()

def tight_layout():
    plt.tight_layout()

def quickplot(xlist=None, ylist=None, color=None): #useful for quickly deducing patterns without excess parameters
    #check params
    if (xlist is None) and (ylist is None):
        print("Both lists (x list and y list) are None")
        xlist, ylist = [], []
        for carrier in range(10):
            xlist.append(carrier)
            ylist.append(carrier)
    if (xlist is None):
        xlist = []
        for carrier in range(len(ylist)):
            xlist.append(carrier)
    if ylist is None:
        ylist = []
        for carrier in range(len(xlist)):
            ylist.append(carrier)
    if len(xlist) == 0:
        print("xlist is empty")
        for carrier in range(10):
            xlist.append(carrier)
    if len(ylist) == 0:
        print("ylist is empty")
        for carrier in range(10):
            ylist.append(carrier)
    if len(xlist) != len(ylist):
        print("Imbalanced lists: fixing...")
        if len(xlist) < len(ylist):
            for carrier in range(len(ylist)-len(xlist)):
                xlist.append(carrier)
        else:
            for carrier in range(len(xlist)-len(ylist)):
                ylist.append(carrier)
    if color is None:
        color = "red"

    #finally, plot the data
    plt.plot(xlist, ylist, color=color)


#note
# lims not needed; check in generate_array_then_graph for the lims. Lims are not needed because they're useless. Just generate values outside the range its calm. Ok maybe i was wrong ngl
def yrangeauto(ylist):
   plt.ylim(min(ylist), max(ylist))
def xrangeauto(xlist):
   plt.xlim(min(xlist), max(xlist))
def xrange(xmin, xmax):
   plt.xlim(xmin, xmax)
def yrange(ymin, ymax):
   plt.ylim(ymin, ymax)

def generate_arrays(minimum_x=None, maximum_x=None, f=None, incrementsperunit=None, givenXMIN=None, givenXMAX=None, givenYMIN=None, givenYMAX=None):  # reciprocal step can also be thought of as gradings between 0 and 1. So the gradings is 100 per unit if this is 100
    max_y = -9999999999999999999999999999999999999999999999999999999999  # arbitrarily small number, so that the first y value is always larger than this
    min_y = 9999999999999999999999999999999999999999999999999999999999  # arbitrarily large number, so that the first y value is always smaller than this
    if str(type(minimum_x)) == "<class 'float'>":
        if str(type(minimum_x)) == "<class 'int'>":
            minimum_x = int(minimum_x)
        else:
            print("missing Min x value  (Unknown Domain Lower Bound [x,..])")
            return ()
    if str(type(maximum_x)) == "<class 'float'>":
        if str(type(maximum_x)) == "<class 'int'>":
            maximum_x = int(maximum_x)
        else:
            print("missing Max x value (Unknown Domain Upper Bound [..,x])")
            return ()
    if f is None:
        print("missing function to generate y axis")
        return ()
    if incrementsperunit is None or incrementsperunit < 1:  # plan is to make parametric using carrier as t and then passing equation of x through
        print("setting default increment to 1 unit")
        incrementsperunit = 1
    # params: color, shw ... fitToscreen are physical, not logical so they're not needed for this step. They will just be passed to graph for final step (delegation)

    min_x = minimum_x
    max_x = maximum_x
    reciprocal_step = incrementsperunit  # so this is a step of 0.01 if reciprocal_step=100. Used to reduce function stepping between values. Use 1 for no stepping
    #smoothing is a default for graphing

    # data generation
    # cartesian only
    coords_x = []
    coords_y = []

    # # first generate and plot x-axis, can be generated beforehand as we have all x values before we have all y values
    # # but don't show the plot yet
    # if showXaxis or showAxes:
    #     x_axis(min_x, max_x)

    for carrier in range((min_x * reciprocal_step), (max_x * reciprocal_step) + 1, 1):  # +1 as the last value is not reached (start, iterations, step)
        # print(carrier)
        x = carrier / reciprocal_step
        coords_x.append(x)
        # merged loops together to perform quicker time
        y = f(x)
        if y > max_y:
            max_y = y
        if y < min_y:
            min_y = y
        coords_y.append(y)  # inside of bracket is the equation

    # # second, generate the y-axis; it has to be generated after all y values are generated, as we need to know the min and max y values to draw the y axis
    # # still don't show the plot yet
    # if showYaxis or showAxes:
    #     y_axis(min_y, max_y)

    # yrange(coords_y)
    # xrange(coords_x)

    #override limits added here as well
    if givenYMIN is not None:
        if givenYMIN < min_y:
            min_y = givenYMIN
    if givenYMAX is not None:
        if givenYMAX > max_y:
            max_y = givenYMAX

    #the minimum x and y as the first two parameters are for the graph generation/for y values. These two are for drawing the x axis
    if givenXMIN is not None:
        if givenXMIN < min_x:
            min_x = givenXMIN
    if givenXMAX is not None:
        if givenXMAX > max_x:
            max_x = givenXMAX


    # then finally graph f(x) using values we generated, and send to graph() which only does plotting. Delegation to reduce repetitive lines
    return (coords_x, coords_y)
    #reduce repition as the comment says below. Maintain redundant copies of passed params and having to update this function
    #every time i update graph() makes no sense. - 4/12/2026
    #this way the code has less repetition (the calc would have to pass thru graph anyway so make graph do checks etc. for axes and fit) -old me

#does not need to be called manually, so it is not provided in package
def x_axis(minimum_x, maximum_x):  # needed for x-axis, do not change
    graph([minimum_x, maximum_x], [0, 0], "black", False, ignoreAxesLabelling=True)  # do not change this, either. Gives y=0 to draw the x axis

#does not need to be called manually, so it is not provided in package
def y_axis(minimum_y, maximum_y):  # needed for y-axis, do not change
    graph([0, 0], [minimum_y, maximum_y], "black", False, ignoreAxesLabelling=True)  # do not change this, either. Gives x=0 to draw the y axis

def polynomialcobf(x, y, degree=1, givenNumberOfIntervals=500, givenXMIN=None, givenXMAX=None, cobfcolor="yellow", functionLabel="Curve of Best Fit", scattercolor="orange", scatterLabel="Scatter Plot", doScatterPlot=True):
    if functionLabel is None:
        functionLabel = f'Polynomial degree {degree}'
    if givenXMIN is None:
        givenXMIN = min(x)
    if givenXMAX is None:
        givenXMAX = max(x)

    try:
        x = np.array(x, dtype=float)
        y = np.array(y, dtype=float)
    except ValueError:
        raise ValueError("x and y must be numeric sequences.")

    if x.shape != y.shape:
        raise ValueError("x and y must have the same length.")
    if degree < 0:
        raise ValueError("Degree must be a non-negative integer.")
    if degree >= len(x):
        raise ValueError("Degree must be less than number of data points.")

    #fit polynomial coefficients
    coeffs = np.polyfit(x, y, 1)

    #create polynomial function from coefficients
    poly_func = np.poly1d(coeffs)

    # Generate smooth x values for plotting the curve
    x_smooth = np.linspace(givenXMIN, givenXMAX, givenNumberOfIntervals)
    y_smooth = poly_func(x_smooth)

    #plot original data points
    if doScatterPlot:
        scatter(x, y, color=scattercolor, label=scatterLabel)

    #plot polynomial fit
    plotData(x_smooth,y_smooth, color=cobfcolor,functionLabel=functionLabel)

    #labels and legend
    # plt.xlabel('X')
    # plt.ylabel('Y')
    # plt.title(f'Polynomial Fit (degree {degree})')
    # plt.legend()
    # plt.grid(True)
    # plt.show()


# def linear_regression_via_sklearn(x ,y):
#     model = lr(fit_intercept=True)
#     model.fit(x,y)
    


def generate_array_then_parametric_graph():
    print("Behind the scenes... NOT FINISHED CRTL+C THIS RN")
    #copy code for generate, then just add z axis, and logically rotate by 90 clockwise, y going up, x going into and out, positive is out, and z is now x
    #basically, we just put z instead of x in plot

def test():
    print("program is present and is running--END OF TEST")