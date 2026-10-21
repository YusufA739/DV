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

# Session 2: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

Question 1

My annotations (in order, if it worked)


{(task|}

- What is a good number of design alternatives to emerge from an initial brainstorming exercise? Why do you think this is the case?
- To what extent do you agree with Corum's statement that _"the goal of the design process is to find a clear thought and then show it."_?
- To what extent do you agree with Corum's statement that _"visualization is not counting"_ and that it should only _"find and show **meaningful** patterns"_?

- Where do Corum's goals fit into Bloom's taxonomies described above?

{|task)}

{(annotation|}

- A first initial design to capture the scope of what data wanted to be collected.

  Then, a few designs that are a bit more refined on what the layout of the data could look like, with multiple different visualisations to exploratively select which is the best representation for the dataset.

  Finally, a single design is chosen and is completed fully for all aspects partially explored or planned in step 2. This designed will be the complete, refined design that covers the scope of visualisation of the data.

  So a minimum of six or seven designs: one initial data scope design, two or three improved visualisations with better scope of data transformation and then finally a design covering all scopes explored in step 2 in more complete detail. Scopes are then dropped from step 2 to step 3 for whichever ones are considered irrelevant for final design, from the group of scopes selected from step 2.

- Sounds true, although I think it should also include ideas that aren't clear as well. Being able to represent ideas that are clear in a visual way isn't improving the cognitive accessibility of the data, as the idea already had a '"clear thought"' behind hit. Being able to take unclear ideas and clarify them for more people improves the cognitive accessibility.

- I agree mostly. Visualisation shouldn't require users or viewers to 'crunch numbers'. For example, in the UK, items displayed price includes VAT, but in the US, it varies between states as there is no national VAT. State-imposed VAT can vary between towns in the same state as well. Some states may have no VAT as well. This is very confusing for people shopping as they would have to calculate the actual price before the till. If visualisation data had users or viewers doing the same, it would defeat the purpose of the visualisation, which should be to allow users to understand data with low effort without having to do any mathematics.

  However, I do believe some numbers would support the data, when used conservatively. Overuse of numbers can negatively impact users, but no numbers reduces how they anchor the sketch to real-world figures.

  Example:
  Having a graph without values is not helpful as it could be easily replaced with a scribble. It would convey the same level of information but if the graph stated on x and y (Quarterly figures) and (Department Net Profit) with scaling, and had 100% as the initial bar and then increasing and decreasing values, we can see how the department does compared to their initial report. We don't even need to fill the whole scale with markings, just 100% and maybe 50% and 150% to show the bar's (linear) scaling.

{|annotation)}


{(task|}

As an example, consider [Sara Weber's train delay scarf](https://www.theguardian.com/world/2019/jan/14/german-train-delay-scarf-ebay-commute).

![Train Delay Scarf](https://staff.city.ac.uk/~jwo/datavis2023b/session02/images/weberScarf.jpg) _Photo: Sara Weber / Twitter_

Is this a data visualization? What elements of it embrace _data humanism_ and _feminist data visualization_?

{|task)}

{(annotation|}

Data humanism - represents Sara Weber's train journeys and the delays within them. It gives us a small view into a slice of her life and how her train journeys are shaped by the environment around her, with the external factors being out of her control.

The scarf itself and the fact it was made by a woman, with data collected by and about a woman emphasises and isolates key ideas of feminist data. The focus for the user is on the physical item of clothing itself. It's more likely to be worn by a woman and the colours used are also indicative; with pink and red having a majority; they can be seen the most out of any other colours. 

{|annotation)}


{(task|}

Can the approach represented by Lupi and Posavec in _Dear Data_ be reconciled with Corum's assertion that "visualization is not counting"? Apart from the subject matter how does personal visualization differ from other forms of data visualization?

{|task)}

{(annotation|}

Yes, as for most of the data visualisations, we can see patterns emerge without knowing exact figures

For example, we don't need to count to see Wednesday has Stefanie Posavec walking through more doors than any other day. Apart from Wednesday, all other days have a reasonable amount of door entries.

We also see she starts and ends the days with the same chunk of doors. We can therefore group the doors into larger, indivisible chunks of doors, and then state where the location of the door group is. So we know the start and end chunks would be same/similar and would most likely be at her house (as she has to return to her house every day to sleep in her bed).

If we were to see a different set of doors, we could then also use the colours seen in the group to tell whose house she stayed at and slept the night. We should then also expect to see the same group or group of colours in the morning (grouping should be matching similar colours and not in order as the doors could be entered and exited in a slightly different order each time - we also deduce the colour patterns as users without precisely looking at the chart, at a first glance. This is why using differing colours for different places is also a good idea)

All the above gives ideas as to how Stefanie's visualisations do not require counting to get the general idea, and even some more nuanced ideas, about her data.

{|annotation)}



{(task|}

Identify the "data ink" and "non-data ink" in the graphics above. Would you consider any of it "chart junk" ? Why do you think some data visualizations include chart-junk?

{|task)}

{(annotation|}

Data Ink has to be the bars in the first image and the pie chart in the second image. Non-Data Ink would be the graphical overlay added to the pie chart which includes fruits, to illustrate the food focus of the polling. It is chart junk however it is useful to make the graph more memorable, rather than just blocks of colour. Each individual seed or colour of the fruit does not convey any information as well however, as stated, it is useful for making the chart more memorable.

{|annotation)}



{(task|}

What is the lie factor of the following [visualization produced by the BBC](https://www.bbc.co.uk/news/uk-politics-46738126)?

![BBC Migration graphic](https://staff.city.ac.uk/~jwo/datavis2023b/session02/images/migration.png)

{|task)}

{(annotation|}

The scale between area of the circle and migrants discovered does not match. Circles seem to have overlap making the chart harder to understand. There also seems to be a specific date range chosen as well, with a day with one of the most migrants chosen to be represented by the graph. We can see there are more days with no migrants found than any found. We can see the median for all of the data is very low in comparison to the data range chosen to represent the data.

{|annotation)}


{(task|}

Consider this [description of an accessible chart makeover](https://www.smashingmagazine.com/2022/07/accessibility-first-approach-chart-visual-design/) and an implementation as 'accessible heat lane chart' in the `bars.md` document in your github gallery folder. To what extent is it influenced by Tufte's minimalism principles and to what extent does it differ?


```elm {v}
heatlane : Spec
heatlane =
    let
        cfg =
            configure
                << configuration (coView [ vicoStroke Nothing ])
                << configuration (coAxis [ axcoLabelFontSize 18 ])
                << configuration (coLegend [ lecoLabelFontSize 18, lecoTitleFontSize 22 ])
                << configuration (coTitle [ ticoFontSize 22 ])

        data =
            dataFromUrl "https://cdn.jsdelivr.net/npm/vega-datasets@2.3/data/cars.json" []

        trans =
            transform
                << binAs [] "Horsepower" "bHorsepower"
                << aggregate [ opAs opCount "" "count" ] [ "bHorsepower", "bHorsepower_end" ]
                << binAs [] "count" "bCount"
                << calculateAs "datum.bCount_end/2" "y"
                << calculateAs "-datum.bCount_end/2" "y2"
                << joinAggregate [ opAs opMax "bCount_end" "maxBCountEnd" ] []

        enc =
            encoding
                << position X [ pName "bHorsepower", pQuant, pAxis [ axTitle "", axGrid False ] ]
                << position X2 [ pName "bHorsepower_end" ]
                << position Y [ pName "y", pAxis [] ]
                << position Y2 [ pName "y2" ]

        enc1 =
            encoding
                << color
                    [ mName "maxBCountEnd"
                    , mOrdinal
                    , mTitle "Count"
                    , mScale [ scScheme "lighttealblue" [] ]
                    ]

        enc2 =
            encoding
                << color
                    [ mName "bCount_end"
                    , mOrdinal
                    , mTitle "Count"
                    ]

        spec1 =
            asSpec [ enc1 [], bar [ maCornerRadius 3, maXOffset 2, maX2Offset -2 ] ]

        spec2 =
            asSpec [ enc2 [], bar [ maXOffset 2, maX2Offset -2, maYOffset -3, maY2Offset 3 ] ]
    in
    toVegaLite
        [ cfg []
        , width 400
        , height 150
        , title "Car engine horsepower distribution" []
        , data
        , trans []
        , enc []
        , layer [ spec1, spec2 ]
        ]
```

{|task)}

{(annotation|}

The graph removes the y axis, but it still includes height of bars. Also has horizontal text only. x axis is horsepower but may be unclear, which shows clear Tufte minimalism. The title differs from Tufte minimalism principles a bit, along with the count label and the labelling of the respective colours. Instead, using a gradient that automatically adjusts blue levels, green levels and red levels mathematically - based on count number - would be better, for meeting Tufte minimalism principles/criteria. There is no need for the bar lengths and the colouring, as this is just redundant information.

Overall, meets some principles, such as reduced non-data ink, but could be reduced more. Also, overlapping data scopes for different visual aspects of the graph (colouring for count and bar height for count)

{|annotation)}

Question 2

Done in same folder
 - newHistogram.md

Question 3

 Image in folder as well

![Cycling Diagram](cycling.png)