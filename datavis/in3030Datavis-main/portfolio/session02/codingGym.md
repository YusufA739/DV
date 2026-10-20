---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml
---

@import "../../lectures/css/datavis.less"

<!-- Everything above this line should probably be left untouched. -->

# Coding Gym 2 : Lists

_These exercises are designed to help you build confidence programming with Elm. They assume no prior experience of coding in any language other than that arising from previous weeks of this module. This document is designed to be viewed in VSCode with litvis so you can add your own code blocks to answer each question._

## 2.1. Lists of items

In the previous gym you created functions that generated single values such as an integer, a floating point number or a String of text. We move on now to consider [lists of items](https://package.elm-lang.org/packages/elm/core/latest/List). Each item can again be a number, some text etc. but now we can create an ordered collection of them.

Lists are indicated with square brackets and items separated with commas. Lists can also be empty. For example:

```elm {l r}
people : List String
people =
    [ "Ada Lovelace", "Alan Turing", "Jacques Bertin" ]


birthYears : List Int
birthYears =
    [ 1815, 1912, 1918 ]


integer1 : Int
integer1 = ceiling (10/3)

integerList : List Int
integerList = [integer1]

listInts : List Int
listInts = List.append birthYears integerList

listInts2 : List Int
listInts2 = listInts ++ birthYears


todoList : List String
todoList =
    []
```

{(task|}

Create separate functions, each in their own code block, that display the following. Remember to include `elm {l r}` in each code block header so you can see the results. If created successfully, you should see the evaluation of each function appear in the preview window.

- the names of two cities you have visited and two you would like to visit
- the integers 70 to 75 inclusive.
- the [triangular numbers](https://en.wikipedia.org/wiki/Triangular_number) with one or two digits.
- The first 5 numbers in the sequence 1/1, 1/2, 1/3,... etc.
- The colours of the rainbow.
- A list of mammals that have eight legs.

{|task)}

```elm {l r}
cities : List String
cities = ["Sydney","Perth","Paris","France"]

integers : List Int
integers = List.range 70 75

triangularNo : List Float
triangularNo = List.map (\x -> 0.5*(x^2) + 0.5*x) (List.map toFloat (List.range 1 20))

reciprocal : List Float
reciprocal = List.map (\x -> 1/x) (List.map (\x -> toFloat x) (List.range 1 5))

colours : List String
colours = ["red","orange","yellow","green","blue","indigo","violet"]

mammals : List String
mammals = []

```

````markdown
note for mammals: no mammal has eight legs, I just checked a google search for it. There's spider, octopus but spiders are not mammals and neither are octopi so i've left it blank

Notes for me:
made some cool functions. Check commit if you want to see old message. Took
up way too much space for my liking
````


## 2.2. In-built functions to generate lists

Elm has a number of functions that make it easier to create lists. In particular [List.range](https://package.elm-lang.org/packages/elm/core/latest/List#range) for creating a range of integers; [List.repeat](https://package.elm-lang.org/packages/elm/core/latest/List#repeat) for creating a list of repeated items, the [cons operator `::`](<https://package.elm-lang.org/packages/elm/core/latest/List#(::)>) for adding an item to a list and the [++](https://package.elm-lang.org/packages/elm/core/latest/Basics#++) operator for combining two lists. For example:

```elm {l r}
firstTen : List Int
firstTen =
    List.range 1 10


fiveGoldRings : List String
fiveGoldRings =
    List.repeat 5 "gold ring"


newKidOnTheBlock : List String
newKidOnTheBlock =
    "New kid" :: [ "old kid", "another old kid" ]


oddsAndEvens : List Int
oddsAndEvens =
    [ 1, 3, 5, 7, 9 ] ++ [ 2, 4, 6, 8 ]
```

{(task|}

Choosing from the list-generating functions above, create separate functions to do the following:

- List the whole numbers (integers) 1992 to 2023 inclusive
- List the integers between -250 and -88 inclusive
- Add your own name added to this group of travellers: `[ "Ripley", "Vasquez", "Bishop", "Burke" ]`
- The word "dozen" repeated half a dozen times.
- Create a single list made up by combining a list of three animals, three vegetables and three minerals.

{|task)}

```elm {l r}
numbers : List Int
numbers = List.range 1992 2023

negNumbers : List Int
negNumbers = List.range -250 -88

travellers : List String
travellers = "Yusuf" :: [ "Ripley", "Vasquez", "Bishop", "Burke" ]

dozenList : List String
dozenList = List.repeat 12 "dozen"

animals : List String
animals = ["giraffe","flatworm","mouse"]

veg : List String
veg = ["carrot","aubergine","cucumber"]

minerals : List String
minerals = ["uraninite","trinitite","torbernite"]


singleList : List String
singleList = List.append animals (List.append veg minerals)


```


## 2.3. Summarising Lists

Elm has some in-built functions that can summarise the contents of a list including [List.length](https://package.elm-lang.org/packages/elm/core/latest/List#length), [List.sum](https://package.elm-lang.org/packages/elm/core/latest/List#sum) and [List.product](https://package.elm-lang.org/packages/elm/core/latest/List#product). For example:

```elm {l r}
firstTenTotal : Int
firstTenTotal =
    List.sum (List.range 1 10)


numberOfAnimals : Int
numberOfAnimals =
    List.length [ "cat", "dog", "chicken" ]


power : Int
power = List.product [ 2, 3, 4 ]


powerTwo : List Int
powerTwo = List.map (\x -> x * x) (List.range 1 20)

```

{(task|}

Using the list-summarising functions above, create separate functions to calculate the following:

- The total of the integers from -250 to -88
- The number of items in the combined list `[] ++ [ "Ripley", "Vasquez", "Bishop", "Burke" ]`
- The mean (average) of all integers from -250 to -88
- 7 factorial (equivalent to `7 * 6 * 5 * 4 * 3 * 2 * 1`)

{|task)}

Note:
avg2 results in the same due to the fact that the numbers are evenly distributed within the range. Therefore, you just add the two endpoints together then divide by two and get the midpoint of both numbers a.k.a. the average (of the whole dataset)

avg2 : Int
avg2 = round( toFloat (start + stop) / 2)

or 

avg2 : Float 
avg2 = toFloat (start + stop) / 2

I have still done the task using lists though

```elm {l r}
start : Int
start = -250
stop : Int
stop = -88
seven : Int
seven = 7
one : Int
one = 1


totalNums : Int
totalNums = List.sum (List.range start stop)

combinedListLength : Int
combinedListLength = List.length ([] ++ [ "Ripley", "Vasquez", "Bishop", "Burke" ])

averageOfRange : Float
averageOfRange = toFloat (List.sum (List.range start stop)) / toFloat (List.length (List.range start stop))

factorial : Int
factorial = List.product (List.range one 7)


```


## 2.4 Tuples

Sometimes we might wish to operate on a very small collection of items rather than a list of unspecified length. For this we can use a [tuple](https://package.elm-lang.org/packages/elm/core/latest/Tuple) which can contain two or three items only. An unlike a list, the items do not need to be of the same type.

Tuples are indicated with round rather than square brackets. For example:

Tuples in Python are usually immutable records

```elm {l r}
ada : ( String, Int )
ada =
    ( "Ada Lovelace", 1815 )
```

{(task|}

Create functions that return tuples or lists of tuples that represent:

- Your name and commuting time.
- A point in 3d space (requiring 3 coordinates)
- A list of 2d coordinates (i.e. each coordinate requiring a pair of coordinate values, but a number of them)

{|task)}

```elm {l r}
yA : (String , Int)
yA = ("Yusuf Ahmed", 2700)

point : (Float,Float,Float)
point = (10.09999990, 0.30000004, 2)

coords : List (Float,Float)
coords = [(0,4),(9,5),(4,1),(2,3)]

```