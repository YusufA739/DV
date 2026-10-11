---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml
---

@import "../../lectures/css/datavis.less"

<!-- Everything above this line should probably be left untouched. -->

Everything below this text is fair game for edits


# Coding Gym 1 : Functions

## Induction

These exercises are designed to help you build confidence programming with Elm. They assume no prior experience of coding in any language and comprise simple tasks that build your familiarity with the process of coding in litvis. In many cases they involve repetitions of limited coding tasks, but just like repeats in a gym, the more you do, the easier it gets.

We will not focus on visualization (for that, see the main lecture notes and exercises), but instead concentrate on basic principles of coding in a functional programming language.

This document and all the other Coding Gyms provide both the exercise instructions, and space for you to complete them by adding your own code.

Make sure you are viewing this page in _VSCode_ and have the litvis preview window open (`Ctrl/Cmd-K` followed by `V`). This should show a nicely formatted version of the page on the right hand side.

{(annotation|}

If you want to add your own notes to this page you can do so conveniently by placing your extra content inside these **annotation labels**, noting carefully the use of the different bracket markers `{`, `(`, `|`, `)` and `}`.

{|annotation)}

{(task|}

HELLO

Like and subscribe to my youtube channel

{|task)}

## 1.1. Simple functions

Helloooooooooooooo

Ok so shorthand notes here as kind of a test of what's going on

l is literal code
r is raw values

the elm thing with 3 backticks is basically a section with a cool squircle border and it looks awesome. I think it's either a squircle or a rectangle with rounded corners (quick search, they are different, and it needs to be a square circle fusion done properly by combining both functions so its smooth. For a rectangle with rounded corners, it just adds a radius to the corners to cut them off and round them, abruptly).


`coolFunctionNumberOne`
`yusufIsMyName`
`camelCaseOnlyOrConventionIDKYetIWillFindOutMaybeNextLectureOrSomething`
^bad -variable- function name


Our first coding exercises will create some functions to return values of some kind. You can give a function any name you like as long as it starts with a lowercase letter and has no spaces. The first line of a function definition is its _type annotation_ and reports the type of value it will generate. In the examples below, `myName` generates a `String` (some text), `myYearOfBirth` an integer (whole number) and `myFavouriteNumber` a floating point number (a number with a decimal point).

Below the type annotation you name the function again followed by `=` and then on a new line indented should be the code that does the work of generating a value to return.

```elm {l r}
myName : String
myName =
    "Ada Lovelace"

yusufName : String
yusufName = "Yusuf Ahmed"


myYearOfBirth : Int
myYearOfBirth =
    1815


sentence1 : String
sentence1 = "This is euler's number btw below"

myFavouriteNumber : Float
myFavouriteNumber =
    2.71828
```

You can create your own function in a _code block_ in your document by using a pair of triple backticks as follows:

````elm {l r}
```elm {l r}
name : String
name = "HELLO"
```
````

````
```elm {l r}
name : String
name = "HELLO"
```
````

````markdown
```elm {l r}
name : String
name = "HELLO"
```
````


````
```
as you can see this is standard writing
nameFunc : String
nameFunc = "HELLO"
```
we can have 3 backticks here
``` ``` ```
````

````markdown
```
text looks different when we specify markdown at the 4 backticks
it has a blue colour to it to show it is markdown text
as you can see this is standard writing
nameFunc : String
nameFunc = "HELLO"
```
we can have 3 backticks here
``` ``` ```
````




```
as you can see this is standard writing as well (NOT STANDARD, it has code font as it is in code block)
nameFunc : String
nameFunc = "HELLO"
 but we can't have 3 bakticks here, otherwise it'll assume it means we want
 the code block to end
```

```markdown
d ```
even saying markdown won't work
but not saying elm means its not elm code so it wont run
and show/have an output to be shown later etc
```

````markdown
```elm {l r}
nameFunc1 : String
nameFunc1 = "HELLO"
```
so, for this one, it highlights the code as normal, but as it's in the markdown block, it will not
run the code at all, so no output will be displayed, even though I put r there
````


```elm {l r}
nameFunc1 : String
nameFunc1 = "HELLO"

But, for this, it will show output as its not in markdown 4 backticks
shows an error on this text
```

without the elm tag it just shows as generic code (font is shown, but no highlighting
```
nameFunc1 : String
nameFunc1 = "HELLO"

But, for this, it will show output as its not in markdown 4 backticks
shows an error on this text
```

With the elm {l } only, it will just show the code, seems to be no diff with or without l (IN PRACTICE, maybe it is but IN PRACTICE, no diff). But without r, there will be no output

with l and r
```elm {l r}
nameFunc1 : String
nameFunc1 = "HELLO"

But, for this, it will show output as its not in markdown 4 backticks
shows an error on this text
```

without r
```elm {l }
nameFunc1 : String
nameFunc1 = "HELLO"

But, for this, it will show output as its not in markdown 4 backticks
shows an error on this text, but its fine as it'll just show it.
Note: it shows this text with the code font, so maybe add markdown around the text
or just 4 backticks
^above is interpreted as code. Not recommended to add comments like this in code
```



The `l` in the code block header means display the literate code in the preview window. `r` (or `raw` if you prefer) means that the value of any functions you create in the block will be displayed in the preview. For most of these coding gym exercises you will need to include at least `r` output so you can see if your function has returned the value you expect.

{(task|}

Create separate functions, that display the following, each in their own `r` code block. If created successfully, you should see the result of each function appear in the preview window. To start you off, I've created a few code blocks for the first few questions below the task window, but you will need to start adding your own after completing the first three functions.

- Your own first name.
- Your own last name.
- The (approximate) number of minutes it takes for you to commute to university.
- The value of [$\pi$](https://en.wikipedia.org/wiki/Pi) truncated to just the first three digits after the decimal point.
- A quote of your choice about data visualization.
- The year of the London Cholera epidemic that led to John Snow mapping clusters of cases around the Broad St pump.

{|task)}

```elm {l r}
myFirstName : String
myFirstName = "Yusuf"
```

```elm {l r}
mySecondName : String
mySecondName = "Ahmed"
```

```elm {l r}
myCommuteTimeMin : Int
myCommuteTimeMin = 60
```

```elm{l r}

## 1.2. Simple functions with operators

As well as assigning numbers or strings directly to a function, you can also get the code to perform calculations with _operators_. For example, to add two numbers together you might have a function:

```elm {l r}
daysWorking : Int
daysWorking =
    5 + 6
```

Other operators you might use include `-` (subtraction), `*` (multiplication), `//` (integer division), `/` (floating point division), `^` (exponentiation, such as `4^2` for four-squared) and `++` for concatenating (joining) strings. These operators can be applied directly to numbers (or strings) or to functions that generate numbers (or strings). If you need to control the order in which operators apply, you can use brackets. For example `2 * (3 + 4)` is 14, not 10.

As with other functions built into the Elm language, you can refer to the [Elm documentation](https://package.elm-lang.org/packages/elm/core/latest/Basics) for examples and details of how to use them.

{(task|}

Create functions to calculate the following and show their output in litvis with `r` output.

- The product of the integers 1 to 6 (i.e. 1 x 2 x 3 x 4 x 5 x 6).
- The number of seconds in the year 1923.
- The result of the division 377/120 bearing in mind the result is not a whole number.

- Your _James Bond name_ (i.e. in the form _lastName_, _firstName_ _lastName_ like "Bond, James Bond").
- The mean (average) of the even numbers from 2 to 10.

{|task)}
