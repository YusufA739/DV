from pathlib import Path

# filepath = (__file__)
# filepath = filepath.split("\\")
# filename = filepath[-1]
# print(filepath)
# print(filename)

# newpath = ""
# for carrier in range(len(filepath)):
#     newpath += "" if filepath[carrier] == filename else filepath[carrier] + "/"


# newpath += "cleaned"
# print(newpath)

# print((Path(__file__).resolve().parent).glob("*.csv"))


allHeaders = []
allRecords = []
# for path in sorted((Path(newpath).resolve().parent).glob("*.csv")):
for path in sorted((Path(__file__).resolve().parent).glob("*.csv")):
    print(path)
    filename = str(path).split("\\")
    filename = filename[-1]
    manufacturerName = filename.split(" ")[0]
    print(manufacturerName)
    data = open(path, 'r').readlines()
    splitRecords = [line.strip().split(',') for line in data]
    headings = splitRecords[0]
    dataRecords = splitRecords[1:]

    with open(str(path), 'w') as f:
        f.write("manufacturer," + ','.join(headings) + "\n")
        for carrier in dataRecords:
            f.write(manufacturerName+"," + ",".join(carrier) + "\n")
        f.close()
