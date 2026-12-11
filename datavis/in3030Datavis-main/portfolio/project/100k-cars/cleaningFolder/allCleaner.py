#Step 1: run this to remove cols with bad data (no point correcting, we have enough, also we dont know what the correct value should be)
# run this step twice to confirm no erroneous records (should just output pass1 complete pass2 complete pass3 complete for each file)
#Able to process cclass and focus.csv even though they are missing some fields
#Without graph option, it can process data in about 3 seconds from all files due to new loop changes

import os

from pathlib import Path

from DesmosKiller.DesmosKiller import *


def main():


    cleanRun = True #tells you if ANY errors were detected in ANY files


    data = []
    for path in sorted(Path(__file__).resolve().parent.glob("*.csv")):
        print(path)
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


        offsetNeeded = []
        currentCumulativeOffset = 0 # once we see an offset all future elems need it applied
        for carrier in range(0,len(headermapper),1):
            if carrier in flaggedAsMissing:
                currentCumulativeOffset += 1

            offsetNeeded.append(currentCumulativeOffset)

        print(offsetNeeded)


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



        for outer in range(3):
            for row in dataRecords:
                if headermapper["year"] not in flaggedAsMissing:#year check
                    if int(row[headermapper["year"] - offsetNeeded[headermapper["year"]]]) > 2026 :
                        print("Year Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")
                if headermapper["price"] not in flaggedAsMissing:#price check
                    if int(row[headermapper["price"] - offsetNeeded[headermapper["price"]]]) < 0 :
                        print("price Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")
                if headermapper["transmission"] not in flaggedAsMissing:#transmission check
                    if (row[headermapper["transmission"] - offsetNeeded[headermapper["transmission"]]]) not in validData[headermapper["transmission"] - offsetNeeded[headermapper["transmission"]]]:
                        print("transmission Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")
                if headermapper["mileage"] not in flaggedAsMissing:#mileage check
                    if int(row[headermapper["mileage"] - offsetNeeded[headermapper["mileage"]]]) < 0:
                        print("mileage Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")
                if headermapper["fuelType"] not in flaggedAsMissing:
                    if (row[headermapper["fuelType"] - offsetNeeded[headermapper["fuelType"]]]) not in validData[headermapper["fuelType"] - offsetNeeded[headermapper["fuelType"]]]:#fuelType check
                        print("fuelType Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")
                if headermapper["tax"] not in flaggedAsMissing:
                    if float(row[headermapper["tax"] - offsetNeeded[headermapper["tax"]]]) < 0:#tax check
                        print("tax Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")
                if headermapper["mpg"] not in flaggedAsMissing:
                    if float(row[headermapper["mpg"] - offsetNeeded[headermapper["mpg"]]]) < 0 :#mpg check
                        print("mpg Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")
                if headermapper["engineSize"] not in flaggedAsMissing:
                    if float(row[headermapper["engineSize"] - offsetNeeded[headermapper["engineSize"]]]) < 0:#engineSize check
                        print("engineSize Error")
                        print("found:", end="")
                        print(row)
                        try:
                            dataRecords.remove(row)
                            cleanRun = False
                        except:
                            print("Already Removed Row for another offence")

            print("Pass",outer + 1,"complete")


        try:
            print(dataRecords[0])
        except:
            print("No data")

        with open(str(path), 'w') as f:
            f.write(','.join(headings) + "\n")
            for carrier in dataRecords:
                f.write(",".join(carrier) + "\n")
            f.close()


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



        # graph(xlist, ylist, xlabel = "year", ylabel = "price", titlelabel = "Car year vs price", scatter = True, color = "blue" )
        # show()
        #add saving from func call
        #change shw to show
        #add giving a path for saving

    if __name__ != "__main__": os.system("cls")
    userMessage = "All files processed successfully with no errors" if cleanRun else "Some files contained errors that may have been fixed. Run this script again to confirm all files are clean"
    print(userMessage)

    print("allCleaner Complete")


if __name__ == "__main__":
    main()

if __name__ != "__main__":
    pass