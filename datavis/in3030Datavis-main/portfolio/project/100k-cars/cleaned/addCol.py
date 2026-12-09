# Step 2: run this to add manufacturer name as a column

from pathlib import Path


# for path in sorted((Path(newpath).resolve().parent).glob("*.csv")):
for path in sorted((Path(__file__).resolve().parent).glob("*.csv")):
    print(path)
    newpath = str(path).split("\\")
    newpath = newpath[0:len(newpath) - 1]
    print(newpath)
    filename = str(path).split("\\")
    filename = filename[-1]
    manufacturerName = filename.split(".")[0]
    print(manufacturerName)
    data = open(path, 'r').readlines()
    splitRecords = [line.strip().split(',') for line in data]
    headings = splitRecords[0]
    dataRecords = splitRecords[1:]

    with open("/".join(newpath) + "/" +manufacturerName+".csv", 'w') as f:
        f.write("manufacturer," + ','.join(headings) + "\n")
        for carrier in dataRecords:
            f.write(manufacturerName+"," + ",".join(carrier) + "\n")
        f.close()
