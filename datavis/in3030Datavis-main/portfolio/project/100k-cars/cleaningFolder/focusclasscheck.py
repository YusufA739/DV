# optional: Check if focus and cclass are just subsets of ford and merc csv files

from pathlib import Path

from DesmosKiller.DesmosKiller import *


def main():


    for path in sorted(Path(__file__).resolve().parent.glob("*.csv")):
        if str(path).split("\\")[-1] in ["ford.csv"]:
            fordData = open(path, 'r').readlines()
            fordSplitRecords = [line.strip().split(',') for line in fordData]
            fordHeadings = fordSplitRecords[0]
            fordDataRecords = fordSplitRecords[1:6] + fordSplitRecords[7:]
        if str(path).split("\\")[-1] in ["merc.csv"]:
            mercData = open(path, 'r').readlines()
            mercSplitRecords = [line.strip().split(',') for line in mercData]
            mercHeadings = mercSplitRecords[0]
            mercDataRecords = mercSplitRecords[1:5] + mercSplitRecords[8:]

            print(mercDataRecords[0])



    for path in sorted(Path(__file__).resolve().parent.glob("*.csv")):
        if not (str(path).split("\\")[-1] in ["focus.csv", "cclass.csv"]):
            continue
        data = []
        data = open(path, 'r').readlines()
        splitRecords = [line.strip().split(',') for line in data]
        headings = splitRecords[0]
        dataRecords = splitRecords[1:]



        print(headings, end=", ")
        print(len(headings))
        no_of_attributes = len(headings)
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
            "model": 0,
            "year": 1,
            "price": 2,
            "transmission": 3,
            "mileage": 4,
            "fuelType": 5,
            "tax": 6,
            "mpg": 7,
            "engineSize": 8
            }

        allHeaders = "model,year,price,transmission,mileage,fuelType,tax,mpg,engineSize".split(",")#taken from the audi dataset. I have manually
        #edited weird names like tax (£) to tax, which is what the rest of the files - those which have tax attribute, have as their one. It's much simpler
        #than tax (£) and makes processing and merging all files into a single file easier
        flaggedAsMissing = []# numbers of which headings are missing, indexed at 0 (Model is therefore index 0, the first attribute)

        for carrier in range(len(allHeaders)):
            if allHeaders[carrier] not in headings:
                print("heading missing:",allHeaders[carrier])
                flaggedAsMissing.append(headermapper[allHeaders[carrier]])#I just clocked I can just put ListObject.append(carrier) oops
        print(flaggedAsMissing)



        validData = []
        unknownValues = []
        for carrier in range(len(headermapper)):
            validData.append([])
            unknownValues.append([])

        validData[headermapper["transmission"]].append("Manual")
        validData[headermapper["transmission"]].append("Automatic")
        validData[headermapper["transmission"]].append("Semi-Auto")

        validData[headermapper["fuelType"]].append("Petrol")
        validData[headermapper["fuelType"]].append("Diesel")
        validData[headermapper["fuelType"]].append("Electric")
        validData[headermapper["fuelType"]].append("Hybrid")



        for outer in range(2):
            if headermapper["year"] not in flaggedAsMissing:
                for row in dataRecords: #year check
                    if int(row[headermapper["year"]]) > 2026 :
                        print("year Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)
            if headermapper["price"] not in flaggedAsMissing:
                for row in dataRecords: #price check
                    if int(row[headermapper["price"]]) < 0 :
                        print("price Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)
            if headermapper["transmission"] not in flaggedAsMissing:
                for row in dataRecords: #transmission check
                    if (row[headermapper["transmission"]]) not in validData[headermapper["transmission"]]:
                        print("transmission Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)
            if headermapper["mileage"] not in flaggedAsMissing:
                for row in dataRecords: #mileage check
                    if int(row[headermapper["mileage"]]) < 0:
                        print("mileage Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)
            if headermapper["fuelType"] not in flaggedAsMissing:
                for row in dataRecords: #FuelType check
                    if (row[headermapper["fuelType"]]) not in validData[headermapper["fuelType"]]:
                        print("fuelType Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)
            if headermapper["tax"] not in flaggedAsMissing:
                for row in dataRecords: #Tax check
                    if float(row[headermapper["tax"]]) < 0:
                        print("tax Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)
            if headermapper["mpg"] not in flaggedAsMissing:
                for row in dataRecords: #MPG check
                    if float(row[headermapper["mpg"]]) < 0 :
                        print("MPG Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)
            if headermapper["engineSize"] not in flaggedAsMissing:
                for row in dataRecords: #EngineSize check
                    if float(row[headermapper["engineSize"] - len(flaggedAsMissing)]) < 0:
                        print("engineSize Error")
                        print("found:", end="")
                        print(row)
                        dataRecords.remove(row)

            print("Pass",outer + 1,"complete")


        try:
            print(dataRecords[0])
        except:
            print("No data")

        # with open(str(path)+" cleaned.csv", 'w') as f:
        #     f.write(','.join(headings) + "\n")
        #     for carrier in dataRecords:
        #         f.write(",".join(carrier) + "\n")
        #     f.close()

        print("Check records, see if they come from other csv file")

        for carrier1 in dataRecords:
            if carrier1[0][0] == "focus":
                for carrier2 in fordDataRecords:
                    if carrier1 == carrier2:
                        pass
                    else:
                        print(dataRecords[0][0])
            
            if carrier1[0][0] == "C Class":
                for carrier2 in mercDataRecords:
                    if carrier1 == carrier2:
                        pass
                    else:
                        print(dataRecords[0][0])



        xlist = [row[headermapper["year"]] for row in dataRecords]
        ylist = [row[headermapper["price"]] for row in dataRecords]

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



        graph(xlist, ylist, xlabel = "Year", ylabel = "Price", titlelabel = "Car Year vs Price", scatter = True, color = "blue" )
        show()
        #add saving from func call
        #change shw to show
        #add giving a path for saving


    print("subset detector Complete. This file has hardcoded values, it is a prototype for verification only")


if __name__ == "__main__":
    main()

if __name__ != "__main__":
    pass