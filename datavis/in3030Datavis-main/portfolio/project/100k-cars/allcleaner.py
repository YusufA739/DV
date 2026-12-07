from pathlib import Path

from desmoskiller import *


data = []
for path in sorted((Path(__file__).resolve().parent).glob("*.csv")):
    print(path)
    data = open(path, 'r').readlines()
    splitRecords = [line.strip().split(',') for line in data]
    headings = splitRecords[0]
    dataRecords = splitRecords[1:]



    print(headings, end=", ")
    print(len(headings))
    # print(data[0] == forddata[1])

    # #find data
    # for carrier in data:
    #     if int(carrier[1]) > 2026 :
    #         print(carrier)


    #remove data
    # for carrier in data:
    #     if int(carrier[1]) > 2026 :
    #         print(carrier)
    #     data.remove(carrier)


    # #confirm data is removed
    # for carrier in data:
    #     if int(carrier[1]) > 2026 :
    #         print(carrier)


    headermapper = {
        "Name": 0,
        "Year": 1,
        "Price": 2,
        "Transmission": 3,
        "Mileage": 4,
        "FuelType": 5,
        "Tax": 6,
        "MPG": 7,
        "EngineSize": 8
        }


    validData = []
    unknownValues = []
    for carrier in range(len(headermapper)):
        validData.append([])
        unknownValues.append([])

    validData[headermapper["Transmission"]].append("Manual")
    validData[headermapper["Transmission"]].append("Automatic")
    validData[headermapper["Transmission"]].append("Semi-Auto")

    validData[headermapper["FuelType"]].append("Petrol")
    validData[headermapper["FuelType"]].append("Diesel")
    validData[headermapper["FuelType"]].append("Electric")
    validData[headermapper["FuelType"]].append("Hybrid")



    for outer in range(2):
        for row in dataRecords: #price check
            if int(row[headermapper["Year"]]) > 2026 :
                print("Year Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)
        for row in dataRecords: #price check
            if int(row[headermapper["Price"]]) < 0 :
                print("Price Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)
        for row in dataRecords: #transmission check
            if (row[headermapper["Transmission"]]) not in validData[headermapper["Transmission"]]:
                print("Transmission Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)
        for row in dataRecords: #mileage check
            if int(row[headermapper["Mileage"]]) < 0:
                print("Mileage Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)
        for row in dataRecords: #FuelType check
            if (row[headermapper["FuelType"]]) not in validData[headermapper["FuelType"]]:
                print("FuelType Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)
        for row in dataRecords: #Tax check
            if float(row[headermapper["Tax"]]) < 0:
                print("Tax Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)
        for row in dataRecords: #MPG check
            if float(row[headermapper["MPG"]]) < 0 :
                print("MPG Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)
        for row in dataRecords: #EngineSize check
            if float(row[headermapper["EngineSize"]]) < 0:
                print("EngineSize Error")
                print("found:", end="")
                print(row)
                dataRecords.remove(row)

        print("Pass",outer + 1,"complete")

    with open(str(path)+" cleaned.csv", 'w') as f:
        f.write(','.join(headings) + "\n")
        f.close()


    xlist = [row[headermapper["Year"]] for row in dataRecords]
    ylist = [row[headermapper["Price"]] for row in dataRecords]

    merged = [y for y in zip(xlist, ylist)]

    merged.sort(key=lambda x: x[0])

    # print(merged)

    # for outer in range(len(xlist)):
    #     current = xlist[outer]
    #     for inner in range(len(xlist) - outer):
    #         if xlist[inner] > current:
    #             temp = current
    #             current = xlist[inner]
    #             xlist[inner] = temp

    # print(xlist == xlist.sort())

    xlist = []
    ylist = []
    for carrier in merged:
        xlist.append(carrier[0])
        ylist.append(carrier[1])



    graph(xlist, ylist, xlabel = "Year", ylabel = "Price", titlelabel = "Ford Year vs Price", scatter = True, color = "blue" )
    show()
    #add saving from func call
    #change shw to show
    #add giving a path for saving