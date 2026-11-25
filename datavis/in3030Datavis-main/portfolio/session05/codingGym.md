---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml
---

@import "../../lectures/css/datavis.less"

<!-- Everything above this line should probably be left untouched. -->

# Coding Gym 5 : Boolean Operators and Filtering

_These exercises are designed to help you build confidence programming with Elm. They assume no prior experience of coding in any language other than that arising from previous weeks of this module. This document is designed to be viewed in VSCode with litvis so you can add your own code blocks to answer each question._

## 5.1. Boolean Operators

Most of the operators and expressions you have created so far in Elm have been to derive either new numbers or new strings from existing numbers and strings (e.g. `3 + 4 * 5` or `"hot" ++ " potatoes"`). We can also create expressions that evaluate to either a Boolean `True` or `False`. For example:

```elm {l}
isDatavis : String -> Bool
isDatavis moduleCode =
    moduleCode == "INM402" || moduleCode == "IN3030"
```

which we can test with shorthand 'triple hat' notation:

^^^elm r=(isDatavis "IN1007")^^^

^^^elm r=(isDatavis "IN3030")^^^

Valid Boolean operators include:

| Operator | Description                           | Example                                           |
| -------- | ------------------------------------- | ------------------------------------------------- |
| `==`     | 'Equal to' test                       | `moduleCode == "IN3030"`                          |
| `/=`     | 'Not equal to' test                   | `moduleCode /= "IN3030"`                          |
| `<`      | 'Less than' test                      | `age < 18`                                        |
| `>`      | 'Greater than' test                   | `record > 0`                                      |
| `<=`     | 'Less than or equal to' test          | `population <= 50000`                             |
| `>=`     | 'Greater than or equal to' test       | `temperature >= 30`                               |
| `&&`     | 'AND' operator                        | `temperature > -5 && temperature <= 30`           |
| `‖`      | 'OR' operator                         | `moduleCode == "INM402" ‖ moduleCode == "IN3030"` |
| `not`    | Negate (reverse) a Boolean expression | `not (favourite == "cat")`                        |

{(task|}

Using Boolean operators, write functions to do the following. You should also add test functions to check they behave as you expect them to (you can use triple hat notation as above or write your own functions in code blocks).

- Determine if a number provided as a parameter is positive or not
- Determine if a string provided as a parameter matches the word `petrichor`
- Determine if a number provided as a parameter is odd (hint, have a look at [modBy](https://package.elm-lang.org/packages/elm/core/latest/Basics#modBy) to help.)
- Determine if a list of numbers provided as a parameter has at least 2 entries
- Determine if a number is not divisible by 5 and is even. ( a mult of 10 btw - proof: both mods meet up every time they get to 10 (use a sine or sawtooth wave or smth))

{|task)}

```elm {l}

positiveNum : Float -> Bool
positiveNum num1 =
  let
    numberCalc num2 = num2 > 0
  in
    numberCalc num1

```
input: 1
^^^elm r=(positiveNum 1)^^^
input: 0.00...01
^^^elm r=(positiveNum 0.0000000000000000000000000000001)^^^
input: 0
^^^elm r=(positiveNum 0)^^^
input: -0.00...01
^^^elm r=(positiveNum -0.0000000000000000000000000000001)^^^
input: -1
^^^elm r=(positiveNum -1)^^^

```elm {l}
dustSmellAfterRain : String -> Bool
dustSmellAfterRain inputString1 = inputString1 == "petrichor"
```

^^^elm r=(dustSmellAfterRain "hello")^^^
^^^elm r=(dustSmellAfterRain "petrichor")^^^

```elm {l}
isEven : Float -> Bool
isEven num1 = 
  let
    twoModder : Float -> Int
    twoModder (number) = modBy 2 (floor number)
    inverse bool = bool == 0
  in
    inverse (twoModder num1)
```
```elm {l}
isEvenRedo : Int -> Bool
isEvenRedo num1 = 
  let
    twoModder (number) = modBy 2 (number)
    inverse bool = bool == 0
  in
    inverse (twoModder num1)
```
Odd and even is only for integers. Oops
^^^elm r=(isEvenRedo 1)^^^
^^^elm r=(isEven 2.1111)^^^
^^^elm r=(isEvenRedo 2)^^^
^^^elm r=(isEvenRedo 3)^^^
^^^elm r=(isEvenRedo -2)^^^
in cs 0 is even and an Natural (idk i didnt make up the rules) I think and google just backed me, its because of array definitions being zero indexed i dont know why they are its just convention atp and too late to change
^^^elm r=(isEvenRedo 0)^^^


``` elm {l}
twoToMakeItTrue : List Float -> Bool
twoToMakeItTrue listingsInt = (List.length listingsInt) >= 2
 
```
^^^elm r=(twoToMakeItTrue [])^^^
^^^elm r=(twoToMakeItTrue [1])^^^
^^^elm r=(twoToMakeItTrue [1,2])^^^
^^^elm r=(twoToMakeItTrue [1,2,3])^^^


```elm {l}
fiverAndEven : Float -> Bool
fiverAndEven num2 =
  let
    checkDP : Float -> Bool
    checkDP number = (number - (toFloat (floor number))) > 0
    inverse bool = bool == False
    isInt number = inverse (checkDP number)
    isEvenn : Float -> Bool
    isEvenn number = (modBy 2 (floor number)) == 0
  in
    (isInt num2) && (modBy 5 (floor num2) == 0) && (isEvenn num2) 

```
convoluted mess or actual gold ^^????

^^^elm r=(fiverAndEven 0)^^^
^^^elm r=(fiverAndEven 1)^^^
^^^elm r=(fiverAndEven 5)^^^
^^^elm r=(fiverAndEven 10.05)^^^
^^^elm r=(fiverAndEven 10)^^^




## 5.2. Filtering Lists

Functions that take a value as input and return either `True` or `False` like the ones you have created in the previous task are called _predicates_. They can be usefully applied to a list of items, _filtering_ the values where the predicate is `True`. For example:

```elm {l r}
smallNumbers : List Int
smallNumbers =
    List.filter (\n -> n > 0 && n < 10) (List.range -100 100)
```

{(task|}

Filter the following lists using the predicates you created in the previous task:

- Filter only the positive numbers in `List.range -100 40`
- Filter only words that match `petrichor` in the following list `["pet rich or", "tiddles", "abc123", "systemDefault", "petrichor", "18Jan2023"]`
- Filter only even numbers in `List.range 1 40`
- Filter only lists of at least 2 entries from the following list of lists:

  ```elm
  [[1,2], [10,11,21,24], [], [0,0,0,0,0,0], [0], [-1,-2,-3]]
  ```

- Provide a list of all the even numbers between 1 and 40 inclusive that are not divisible by 5

{|task)}


```elm {l}
positiveOnly : List Int -> List Int
positiveOnly list1 = 
  let
    positiveOrNot : Int -> Bool
    positiveOrNot number = number > 0
  in
    List.filter (positiveOrNot) (list1)

```

^^^elm r=(positiveOnly (List.range -100 40))^^^

``` elm {l}
exList : List String
exList = ["pet rich or", "tiddles", "abc123", "systemDefault", "petrichor", "18Jan2023"]

filterWords : List String -> List String
filterWords list1 = List.filter (\n -> n == "petrichor") list1
```

^^^elm r=(filterWords exList)^^^

``` elm {l}
evenNums : List Int -> List Int
evenNums nums =
  let
    even : Int -> Bool
    even num = (modBy 2 num) == 0
  in
    List.filter even nums
```


^^^elm r=(evenNums (List.range 1 40))^^^

``` elm {l}
min2val : List Int -> 

```

