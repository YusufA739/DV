---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml

elm:
  dependencies:
    gicentre/elm-vegalite: latest
    gicentre/tidy: latest
---

@import "../../lectures/css/datavis.less"

```elm {l=hidden}
import Tidy exposing (..)
import VegaLite exposing (..)
```

<!-- Everything above this line should probably be left untouched. -->

# Session 3: Practical Exercises


### 1. Tidying Data Tables

Which of the following tables are in 'tidy' format? For those that are not, provide a tidy version of the table (you can do this manually by adding markdown tables to this document – there's no need to use elm code to do so.)

#### (a) UK General Election Results 2019

| Party                     | percentVote | numMPs |
| :------------------------ | ----------- | ------ |
| Conservative              | 43.6        | 365    |
| Labour                    | 32.2        | 202    |
| Scottish National Party   | 3.9         | 48     |
| Liberal Democrats         | 11.6        | 11     |
| Democratic Unionist Party | 0.8         | 8      |

#### (b) Tokyo 2021 Paralympic Medal Table

| Rank | Country | NumGold | NumSilver | NumBronze |
| ---- | :------ | ------- | --------- | --------- |
| 1    | China   | 96      | 60        | 51        |
| 2    | GB      | 41      | 38        | 45        |
| 3    | US      | 37      | 36        | 31        |
| 4    | RPC     | 36      | 33        | 49        |


| Rank | Country | MedalType  | NumberWon  |
| ---- | :------ | ---------- | ---------- |
| 1    | China   | Gold       | 96         |
| 1    | China   | Silver     | 60         |
| 1    | China   | Bronze     | 51         |
| 2    | GB      | Gold       | 41         |
| 2    | GB      | Silver     | 38         |
| 2    | GB      | Bronze     | 45         |
| 3    | US      | Gold       | 37         |
| 3    | US      | Silver     | 36         |
| 3    | US      | Bronze     | 31         |
| 4    | RPC     | Gold       | 36         |
| 4    | RPC     | Silver     | 33         |
| 4    | RPC     | Bronze     | 49         |

I think this melting of this was unnecessary as its in tidy form already


(RPC = Russia Paralympic Committee)

#### (c) Mexico weather station temperature readings

| id      | date       | maxTemperature | minTemperature |
| ------- | ---------- | -------------- | -------------- |
| MX17004 | 2010-01-30 | 27.8           | 14.5           |
| MX17004 | 2010-02-02 | 27.3           | 14.4           |
| MX17004 | 2010-02-03 | 24.1           | 14.4           |
| MX17004 | 2010-02-11 | 29.7           | 13.4           |
| MX17004 | 2010-02-23 | 29.9           | 10.7           |
| MX17004 | 2010-03-05 | 32.1           | 14.2           |
| MX17004 | 2010-03-10 | 34.5           | 16.8           |
| MX17004 | 2010-03-16 | 31.1           | 17.6           |
| MX17004 | 2010-04-27 | 36.3           | 16.7           |
| MX17004 | 2010-05-27 | 33.2           | 18.2           |

#### (d) UK General Election Results 2017 and 2019

| Party                     | percentVote2017 | numMPs2017 | percentVote2019 | numMPs2019 |
| ------------------------- | --------------- | ---------- | --------------- | ---------- |
| Conservative              | 42.3            | 317        | 43.6            | 365        |
| Labour                    | 40.0            | 262        | 32.2            | 202        |
| Scottish National Party   | 3.0             | 35         | 3.9             | 48         |
| Liberal Democrats         | 7.4             | 12         | 11.6            | 11         |
| Democratic Unionist Party | 0.9             | 10         | 0.8             | 8          |


| Party                     | Year | percentVote | numMPs |
| ------------------------- | ---- | ----------- | ------ |
| Conservative              | 2017 | 42.3        | 317    |
| Labour                    | 2017 | 40.0        | 262    | 
| Scottish National Party   | 2017 | 3.0         | 35     | 
| Liberal Democrats         | 2017 | 7.4         | 12     | 
| Democratic Unionist Party | 2017 | 0.9         | 10     | 
| Conservative              | 2019 | 43.6        | 365    |
| Labour                    | 2019 | 32.2        | 202    |
| Scottish National Party   | 2019 | 3.9         | 48     |
| Liberal Democrats         | 2019 | 11.6        | 11     |
| Democratic Unionist Party | 2019 | 0.8         | 8      |


Note:
melted data is not necessarily tidy or not tidy (?)

### 2. Tidying tables programmatically

For those tables in the previous question that are not in tidy format, create functions to create and tidy them using Tidy's [fromCSV](https://package.elm-lang.org/packages/gicentre/tidy/latest/Tidy#fromCSV) and [gather](https://package.elm-lang.org/packages/gicentre/tidy/latest/Tidy#gather) functions. Confirm you have tidied the tables correctly by displaying the tables using [tableSummary](https://package.elm-lang.org/packages/gicentre/tidy/latest/Tidy#tableSummary).


``` elm {l=hidden }
table1 : Table
table1 = """Party,percentVote2017,numMPs2017,percentVote2019,numMPs2019
Conservative,42.3,317,43.6,365        
Labour,40.0,262,32.2,202        
Scottish National Party,3.0,35,3.9,48         
Liberal Democrats,7.4,12,11.6,11         
Democratic Unionist Party,0.9,10,0.8,8"""
    |> fromCSV
    |> gather "dataTypeAndYear" "value" [("percentVote2017", "percentVote2017"),("percentVote2019", "percentVote2019"),("numMPs2017", "numMPs2017"),("numMPs2019", "numMPs2019")]
    |> bisect "dataTypeAndYear" (splitAt -4) ("newCandidateColumns","year")
    |> spread "newCandidateColumns" "value"
```

^^^elm {m=(tableSummary -1 table1)}^^^


```elm {l=hidden}
table100 : Table
table100 = """
Rank,Country,NumGold,NumSilver,NumBronze 
1,China,96,60,51        
2,GB,41,38,45        
3,US,37,36,31        
4,RPC,36,33,49"""
    |> fromCSV
    |> gather "medalType" "numWon" [("NumGold","Gold"),("NumSilver","Silver"),("NumBronze","Bronze")]


```

^^^elm {m=(tableSummary -1 table100)}^^^


-1 is final row position, like python indexing

- gather puts all headers in one column and values in the other
- bisect then gets the column with headers and splits it up, using splitAt; it puts the first part in the first new col name given and the second part, years in the second new col name given, called years in this example
- finally, it spreads the data. This means it uses the given column and the values in it, to create new header names. It then puts the values into that column by seeing which records in the bisect part had the specific new col names and then sorts the data into those columns, creating new records that will say the party name 



### 3. Data Challenge 1: Global Development Literate Data and Visualization

Using [badTeethData.md](https://staff.city.ac.uk/~jwo/datavis2023b/session05/badTeethData.md) and [badTeethVisualization.md](https://staff.city.ac.uk/~jwo/datavis2023b/session05/badTeethVisualization.md) as templates, try changing the data source from bad teeth to some other measure of global development. You can find a large selection of data at [Gapminder](https://www.gapminder.org/data/).


```elm {l=hidden v}
computerAccess : Spec
computerAccess =
    let
        data =
            dataFromUrl "personal_computers_per_100_people.csv" []
            

        trans =
            transform
                << foldAs [ "1990", "1995", "2000", "2006" ] "year" "computers"
                << filter (fiExpr "datum.computers != null && datum.computers != ''")
                << filter (fiExpr "indexof(['China','India','UK','USA','Russia','Australia','Nigeria','Egypt','South Africa'], datum.name) >= 0")

        enc =
            encoding
                << position X [ pName "year", pOrdinal, pTitle "Year" ]
                << position Y [ pName "computers", pQuant, pTitle "Personal computers per 100 people" ]
                << color [ mName "name", mTitle "Country" ]
                << detail [ dName "name" ]
    in
    toVegaLite [ width 500, height 300, data, trans [], enc [], line [] ]
```

The four countries provide contrasting examples of adoption over time. The original CSV remains the source of record, while the transformation is documented alongside the visualization so the reshaping can be repeated and reviewed.
### 4. Data Challenge 2: Titanic Survival

This simple stacked bar chart compares passenger counts across ticket classes, with each bar divided by survival outcome.

```elm {l=hidden v}
h2 : Spec
h2 =
    let

        data =
            dataFromUrl "https://gicentre.github.io/data/titanic/titanic.json" []
        cfg = 
            configure
                << configuration (coView [vicoStroke Nothing])
                << configuration ((coAxis [
                    axcoDomain False,
                    axcoGrid False,
                    axcoLabels True,
                    axcoTicks False,
                    axcoTitleFontSize 10
                ]))
                
        enc =
            encoding
                << position X
                    [ pName "pclass"
                    , pAxis [ axTitle "pclass", axLabelAngle 0, axTicks False ]
                    ,pOrdinal
                    ,pTitle "Ticket Class"
                    ]
                << position Y [ pAggregate opCount, pTitle "Number of passengers" ]
                << color [
                    mName "survived",
                    mOrdinal,
                    mTitle "Survival (0 = died, 1 = survived)"
                    ]
    in
    toVegaLite [width 500, height (500 /1.62), data, enc [], bar [] ]
```


---

_Check your progress._

- [x] I can manipulate data sources externally such as in a spreadsheet or (for data science students) with Python.
- [ ] I can create a separate literate data document that contains data and a description of how it has been shaped, then `follow` it to create a separate literate visualization document.
- [ ] Use the [Tidy package](https://package.elm-lang.org/packages/gicentre/tidy) to import CSV text, _gather_, _join_ and display tables.
- [ ] Use elm-vegalite's [transform](https://package.elm-lang.org/packages/gicentre/elm-vegalite/latest/VegaLite#transform) and [filter](https://package.elm-lang.org/packages/gicentre/elm-vegalite/latest/VegaLite#filter) functions to select data from within a Vega-Lite specification.

---

