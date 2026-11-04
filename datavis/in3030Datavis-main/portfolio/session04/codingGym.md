---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml
---

@import "../../lectures/css/datavis.less"

<!-- Everything above this line should probably be left untouched. -->

# Coding Gym 4 : Piping and Anonymous Functions

_These exercises are designed to help you build confidence programming with Elm. They assume no prior experience of coding in any language other than that arising from previous weeks of this module. This document is designed to be viewed in VSCode with litvis so you can add your own code blocks to answer each question._

## 4.1. Pipes

So far you have used brackets to control the order of expression evaluation. For example,

```elm
cos (sqrt (7 + 8))
```

means first evaluate 7+8, then find its square root, then finally calculate the cosine of that value.

An alternative to using brackets is the [pipe operator](https://package.elm-lang.org/packages/elm/core/latest/Basics#always), symbolised by `|>`. This allows you to control the order of evaluation in a more natural left-to-right reading order without the need to nest brackets. Using the right pipe operator, the expression above could be expressed as

```elm
7 + 8 |> sqrt |> cos
```

More generally, `b (a)` is equivalent `a |> b`. This process of 'chaining' functions is particularly useful when expressions become more complicated.

{(task|}

Modify each of the functions q1-q5 below so they use the right pipe operator in place of brackets. After doing so, the result of the evaluation should remain unchanged.

{|task)}

```elm {l r}
q1 : Float
q1 =
    sqrt (13 + 14)
answer1 : Float
answer1 = 13+14 |> sqrt
```

```elm {l r}
q2 : List String
q2 =
    List.reverse (String.words (String.toUpper "Battle ends and down goes Charles father"))

answer2 : List String
answer2 = "Battle ends and down goes Charles father" |> String.toUpper |> String.words |> List.reverse

```

```elm {l r}
q3 : List Float
q3 =
    List.map toFloat (List.range 1992 2023)

answer3 : List Float
answer3 = List.range 1992 2023 |> List.map toFloat
```

```elm {l r}
q4 : Float
q4 =
    let
        third x =
            x / 3
    in
    List.sum (List.map third (List.map toFloat (List.range 1 33)))

answer4 : Float
answer4 =
    let 
        third number =
            number/3
    in
        List.range 1 33 |> List.map toFloat |> List.map third |> List.sum
```

```elm {l}
q5 : Int -> Int -> Int
q5 minVal maxVal =
    let
        square x =
            x * x
    in
    List.sum (List.map square (List.range minVal maxVal))

answer5 : Int -> Int -> Int
answer5 minVal maxVal = 
    let 
        square num =
            num * num
    in
        List.range minVal maxVal |> List.map square |> List.sum
```

_To see the result of function q5, we can test it with an example pair of numbers:_

```elm {l r}
testQ5 : Int
testQ5 =
    q5 4 15
answer5Test : Int
answer5Test =
    answer5 4 15
```

## 4.2 Anonymous functions

So far we have created functions by giving them a name. This is useful especially when we need to re-use functions on more than one occasion. But sometimes, we might only wish to use a function in one place. We can create more compact _anonymous functions_ (also called _lambda expressions_) by listing parameters after the `\` symbol and the function itself after the `->` symbol. For example:

```elm
inc : Int -> Int
inc n =
    n + 1
```

can be expressed as the anonymous function:

```elm
\n -> n + 1
```

This is especially common when providing a function to `List.map`:

```elm {l}
incByOne : List Int -> List Int
incByOne myList =
    List.map (\n -> n + 1) myList
```

```elm {l r}
newList : List Int
newList =
    incByOne [ 10, 20, 30, 40 ]
```

{(task|}

Re-express the map functions in the following (from last week) as anonymous functions (that is, you should no longer need a separate `let...in` but instead place the anonymous function directly after `List.map`)

{|task)}

```elm {l}
potato : List String -> List String
potato myList =
    let
        addSpud word =
            word ++ " potato"
    in
    List.map addSpud myList

lastWeeksAnswer : List String -> List String
lastWeeksAnswer listWords = List.map (\x -> x ++ " potato") listWords
```

```elm {l}
inc2023 : List Int -> List Int
inc2023 xs =
    let
        add2023 x =
            x + 2023
    in
    List.map add2023 xs
add2023ToList : List Int -> List Int
add2023ToList listNum = List.map (\x -> x+2023) listNum
```

```elm {l}
quintuple : List Int -> List Int
quintuple myList =
    let
        times5 a =
            a * 5
    in
    List.map times5 myList

timesFive : List Int -> List Int
timesFive intList = List.map (\z -> z *5) intList
```

```elm {l}
sumSq : List Float -> Float
sumSq myList =
    let
        sq num =
            num * num
    in
    List.sum (List.map sq myList)

varianceStep1 : List Float -> Float
varianceStep1 givenList = List.sum (List.map (\x -> x *x) givenList)
```

Functions usage here
```elm {r}
sentence1 : List String
sentence1 = potato ["","",""]
sentence2 : List String
sentence2 = lastWeeksAnswer ["","",""]

numbers1 : List Int
numbers1 = inc2023 [0,0,0]
numbers2 : List Int
numbers2 = add2023ToList [0,0,0]

quintList1 : List Int
quintList1 = quintuple [0,1,2]
quintList2 : List Int
quintList2 = timesFive [0,1,2]

sum1 : Float
sum1 = sumSq [0,1,2,3]
sum2 : Float
sum2 = varianceStep1 [0,1,2,3]
```