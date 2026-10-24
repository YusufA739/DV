---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml
---

@import "../../lectures/css/datavis.less"

<!-- Everything above this line should probably be left untouched. -->

# Coding Gym 3 : Parameterising and Transforming Lists

_These exercises are designed to help you build confidence programming with Elm. They assume no prior experience of coding in any language other than that arising from previous weeks of this module. This document is designed to be viewed in VSCode with litvis so you can add your own code blocks to answer each question._

## 3.1. Functions with Parameters

The functions you have created in the previous gyms return the same value every time they are called. You can customise what they return by providing input _parameters_ that are used to generate the output. Parameters are indicated in a type annotation, naming their type and separating each of them and the output with a `->` symbol. For example:

```elm {l}
add : Float -> Float -> Float
add firstNum secondNum =
    firstNum + secondNum

myAdd : Float -> Float -> Int
myAdd firstNum secondNum =
    round (firstNum + secondNum)

greeting : String -> String
greeting name =
    "Good evening, " ++ name
```

Parameterised functions can be _called_ by providing values for each of the parameters after the function name. For example:

```elm {l r}
summary : Float
summary =
    add 120 84
```

```elm {l r}
welcomeMessage : String
welcomeMessage =
    greeting "Ada Lovelace"
```

{(task|}

Create separate parameterised functions, each in their own code block, that do the following. Each code block should have the header `elm {l}`. To see the result, you should create separate code blocks with the header `elm {l r}` and than call the functions you have created providing values for the parameters. See the examples `summary` and `welcomeMessage` above if you are unsure. If created successfully, you should see the evaluation of these functions appear in the preview window.

- A function that given two words as `String` parameters returns a single string with the words separated by the word 'or'.
- A function that given a single `String` parameter representing a colour, returns "My second favourite colour is ", naming the colour provided.
- A function to add three numbers provided as parameters.
- A function that creates a list of integers from 1 to a number provided as a parameter.
- A function that given two `Float` parameters, provides the square root of the sum of their squares.

{|task)}

```elm {l}
stringOr : String -> String -> String
stringOr str1 str2 = str1 ++ " or " ++ str2
```

```elm {l}
secFavColor : String -> String
secFavColor colour = "My second favourite colour is " ++ colour
```

```elm {l}
tripleAdd : Float -> Float -> Float -> Float
tripleAdd one two three = one + two + three
```

```elm {l}
genList : Int -> List Int
genList final = List.range 1 final
```

```elm {l}
hyp : Float -> Float -> Float
hyp num1 num2 = sqrt (num1^2 + num2 ^2)
```

```elm {l r}
call1 : String
call1 = stringOr "yellow" "green"

call2 : String
call2 = secFavColor "yellow"

call3 : Float
call3 = tripleAdd -4.1 5.9 6.5

call4 : List Int
call4 = genList 19

call5 : Float
call5 = hyp 0.9 1.2
```


## 3.2. Transforming Lists

Just as we applied operators to individual items, we can apply them to all the items in a list. This is commonly achieved with the in-built function [List.map](https://package.elm-lang.org/packages/elm/core/latest/List#map). This function takes two parameters: the first is the function that will be applied to each item in the list and the second is the list itself. For example to increment all the values in a list by 1 we could do the following:

```elm {l}
incByOne : List Int -> List Int
incByOne myList =
    let
        incFunc num =
            num + 1
    in
    List.map incFunc myList

listToFloat : List Int -> List Float
listToFloat myList =
    let
        floater num =
            toFloat num
    in
    List.map floater myList

```

```elm {l r}
newList : List Int
newList =
    incByOne [ 10, 20, 30, 40 ]
```

{(task|}

Create separate parameterised functions, each in their own code block, that do the following. Each code block should have the header `elm {l}`. Test them by creating separate functions that supply the list as a parameter (like `newList` above)

- A function that given a list of words, adds the word "potato" to each of them.
- A function that adds 2023 to all the items in a list of numbers.
- A function that creates a new list that comprises the numbers in a given list multiplied by 5.
- A function that finds the sum of the squares of all numbers in a list (_Hint: You may find the function [List.sum](https://package.elm-lang.org/packages/elm/core/latest/List#sum) helpful here_).
- A function that given an integer, creates a list of multiples of 5 (5, 10, 15 etc.) from 5 to that integer.

{|task)}

``` elm {l}
potatofier : List String -> List String
potatofier wordList = 
    let
        oneWordPotato word = word ++ "potato"
    in
    List.map oneWordPotato wordList
```

``` elm {l}
twentyTwentyThreeinator : List Int -> List Int
twentyTwentyThreeinator mason = 
    let
        adder number = number + 2023
    in
    List.map adder mason

```

``` elm {l}
fiveMultiplier : List Float -> List Float
fiveMultiplier list = List.map (\x -> x * 5) list
```

``` elm {l}
meanSquareNoRoot : List Float -> Float
meanSquareNoRoot mason =
    let
        squareHelper singleNumber = singleNumber * singleNumber
        listSquareHelper aList = List.map squareHelper aList
    in
        List.sum (listSquareHelper mason)
```

```elm {l}
fiveTimesTables : Float -> List Int
fiveTimesTables end = 
    let
        fiveActivator basicNumber = basicNumber * 5
        scaledDownEndPoint = (floor (end/5))
        scaledDownList = List.range 1 scaledDownEndPoint

        finalLineButHereInstead = List.map fiveActivator scaledDownList

    in
       finalLineButHereInstead

```

```elm {l r}
words : List String
words = potatofier ["hello","my","name","is","yusuf"]

numbers : List Int
numbers = twentyTwentyThreeinator (List.map (\x -> x + 100) (List.range 0 27))

productOfFive : List Int
productOfFive = List.map (\x -> round x) (fiveMultiplier
    (List.map (\x -> toFloat x) (List.range 10 20))
    )

msqList : Float
msqList = meanSquareNoRoot (List.map (\x -> toFloat x) (List.range 0 1000))


fivers0 : List Int
fivers0 = fiveTimesTables 29
fivers1 : List Int
fivers1 = fiveTimesTables 30
fivers2 : List Int
fivers2 = fiveTimesTables 31
```