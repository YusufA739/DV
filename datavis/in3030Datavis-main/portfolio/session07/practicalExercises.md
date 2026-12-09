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

# Session 7: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}


### 1. Juxtaposition vs Superposition vs Direct Encoding

Complete the following table providing a rationale for your layout choice (one of (J)uxtapose, (S)uperpose and (D)irect encoding) for each research question.

| Research Question   | J, S or D? | Rationale |
| ---------- | ---------- | --------- |
| How do monthly rainfall patterns compare in Sheffield and Manchester?  |S|Values will be comparable to each other as both measure rainfall. The y axis ranges should be a similar order of magnitude|
| In which age cohorts have covid cases changed the most over time? |J|Shows difference and interpolates, which gives a view on how rapidly cases stopped or how slowly, if at all, cases didn't stop for age groups.|
| How do numbers of goals scored over a 5 decades vary between football teams? |D|Shows differences. Compare to the year before or an anchor year, to show how their performance is over time in comparison to the anchor year (the first year in domain)|
| To what extent does penguin morphology vary by island? |J|Each chart for each characteristic is shown in a different chart|

### 2. Parallel Coordinates Plots

Using the penguin data parallel coordinate plot and scatterplot matrix discussed above for reference,

- What would positively and negatively correlated pairs variables look like on a parallel coordinate plot?
positive correlation has all the pair lines being parallel. For negative correlation, there would be a middle cross point where the small value go to larger ones and larger ones to smaller values, from one side to the other. No correlation would be random destination on the next axis line (To Axis line) from the current one as you travel up the From Axis line
- Do crossing lines have any meaning? What is your reasoning?
Negative correlation or no correlation depending on how many unique cross points there are and how far away they are from the main cross point(s)
- What are the relative advantages and disadvantages of the parallel coordinate plot compared with the scatterplot matrix?

Easy to see how many variables translate from one to the next
Looks informative on how different variables link to one another without using more graphs
Less data ink wastage (not multiple graphs and wasted space)

Messy layout and hard to discern pattern at first glance
Too many variable comparions for user tasks (depending on how many vars are compared)
Cannot easily compare multiple groups due to layout. Superposing two or more groups is hard to read

### 3. Layout in your datavis project

Thinking about your research questions for your datavis project, jot down some notes prompted by the following questions:

- What kinds of comparison task should your visualization be able to support in order to answer your research questions?
values of different types and from different groups of data superposed for similar data and juxtaposed for differing data
- How will you use position within any given chart design to support comparison?
using scaling to show difference in values that have large discrepancy. Overlay two datasets to show differences over time for prices of certain aspects
- How might you arrange multiple views via superposition, juxtaposition and direct encoding to support comparison?
juxtaposed views would be smaller to fit more views easier, direct encoding would be done within the same car brand for the same data type and superposition for the same data type but from differing brands

---