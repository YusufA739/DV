# Step 3: merge all files

from pathlib import Path


def main():


    recordCollection = []
    globalHeadings = []
    # for path in sorted((Path(newpath).resolve().parent).glob("*.csv")):
    for path in sorted((Path(__file__).resolve().parent).glob("*.csv")):
        # print(path) #debugging
        newpath = str(path).split("\\")
        newpath = newpath[0:len(newpath) - 1]
        # print(newpath) #debugging
        filename = str(path).split("\\")
        filename = filename[-1]
        manufacturerName = filename.split(".")[0]
        # print(manufacturerName) #debugging
        data = open(path, 'r').readlines()
        splitRecords = [line.strip().split(',') for line in data]
        headings = splitRecords[0]
        if len(globalHeadings) == 0:
            globalHeadings = headings
        dataRecords = splitRecords[1:]

        recordCollection.append(dataRecords)#add to allData


    with open("/".join(newpath) + "/" +"datasetAggregate"+".csv", 'w') as f:
        f.write(",".join(globalHeadings) + "\n")
        for recordGroup in recordCollection:
            for record in recordGroup:
                f.write(",".join(record) + "\n")
        f.close()


    print("mergeAll Complete")


if __name__ == "__main__":
    main()

if __name__ != "__main__":
    pass