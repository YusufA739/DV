---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/project.yml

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

# Data Visualization Project Reflection

{(whoami|} {|whoami)}

{(task|}

You should complete this datavis project reflection document and submit it, along with **your visual data story** on **Moodle** by **Sunday 20th December, 5pm UK time**. Submissions will be awarded up to **80 marks** towards your coursework assessment total. These marks are split across the two documents (40 marks for **project_reflection.md** and 40 marks for **visual_story.md**).

{|task)}

## User Tasks

### Old User Tasks

#### RQ 1: Which manufacturer has the highest depreciation over time?

UT 1: Compare prices of models offered by manufacturers over time.
UT 2: Using the visualisation chosen, identify which manufacturer has steepest gradient for depreciation (or other analogue for gradient, if using another visualisation).


#### RQ 2: Which manufacturer has the most stable price as mileage increases?

UT 3: Visualise the relationship between mileage and lisiting price.
UT 4: Visualise the trend of UT3 against other manufacturers.

#### RQ 3: Which manufacturer has the highest total sales price for its most popular car?

UT 5: Aggregate all listing prices for the most popular model for each manufacturer.
UT 6: Compare UT5 against other manufacturers.

#### RQ 4: How does mileage relate to fuel type?

UT 7: Visualise mileages and fuel type relationship.
UT 8: If a difference is seen in UT7, it should reason to the user why these differences are shown by showing other trends with fuel type.

#### RQ 5: Do diesels really have better MPG than petrol cars?

UT 9: Compare petrol and diesel MPG against each other.
UT 10: Show how diesel has better economy but how motorway speeds aren't always common for everyone.
UT 11: Show which car type has the best overall MPG but also fuel price and link to running cost.

##### Changes made

Most of the original RQs were changed as they couldn't be answered by the initial dataset or were too ambitious (RQ1: there was no depreciation data in the original dataset; RQ2: was reworded into which )


### New User Tasks

#### RQ 1: Are younger people using cars as much as they used to?

UT 1: Compare trips against time and show how its decreasing over time.
UT 2: Explain how the same demographic shows that newer younger people are driving less, which is why it's decreasing. It isn't the same young people driving.

#### RQ 2: Well, why are we seeing reduced car usage?

UT 3: Show price increases of cars across all manufacturers.
UT 4: Show how fuel prices have gone up.

#### RQ 3: If I were a young person buying looking for a cheap, first car, who do I purchase from?

UT 5: Show how prices increase over time.
UT 6: Compare listing prices for each manufacturer and show who is the best.
UT 7: See which manufacturer has the lowest change with years in price compared to the other car manfuacturers.

#### RQ 4: Are there any manufacturing years we should avoid from Vauxhall?

UT 8: Compare mileage over time for Vauxhall models.
UT 9: See how each year does compared to the rest of the years (year-on-year trend).
UT 10: See the trend of mileage over years, identify a peak and suggest avoiding it by highlighting in a different colour for that year.

#### RQ 5: How well do Vauxhalls do on fuel economy?

UT 11: Compare MPG across Vauxhall models.
UT 12: Show how some Petrol models still have good MPG but Diesel is better overall. Give some freedom to choose Petrol. Some local fuel pumps might have it a decent amount cheaper than Diesel (compare diesel and petrol)
UT 13: Compare pricing and mileage as well as other statistics with MPG to summarise an affordable list of cars, from the massive dataset, to show a case of us actually narrowing down some selections to use (summarise a few cars into a final graph, with important statistics shown).


## Design Alternatives

### Travel habits

As the dataset chosen has multiple groups, stacked barcharts could be good. We would see specific colours decrease over time. But, they get harder to compare as we increase entries on the x axis, in my opinion. If I am finding it hard to read, I cannot expect others to easily discern a pattern at a glance - which is how others will look at it. They will not spend nearly as much time as myself staring at the graphs.

Line graphs are the go-to chart. They're easy to work with and clearly show the data in a format that does not waste time making everything "pretty". The issue is that some may look untidy or might be hard for people from non-stem backgrounds to read. It should be noted as a good starting point and any issues with the visualisation of the line graph help us to know which alternative is best to use. I'm guessing for me, it would be fine to read the information, but for others who don't know what the dataset is about, it makes more sense to go toward something like streamgraph

The final design uses a streamgraph, which combines the principles of barchart area, along with the easy-to-read nature of a line graph. This avoid cluttering as there is no overlapping of lines, as there would be with a normal line graph. There are two distinct groups encoded as they have unique data points that would otherwise make the graph look "spiky" as it transitions between each group. Both groups still follow the same pattern, just offset from each other. The colouring allows each group to be easily discerned from one another

The issue with y axis centered stacking is that there is not a zero point near the origin. The zero point is measured by amplitude around the center. This makes it visually appealing but hard to read. Tufte minimalism tells us to remove unnecessary labelling. We know that the bigger the area, the more trips per person, per year. But, due to this, we don't know if people take 100 or just 1 trip a day, per year, per person. A line graph only would be better in this case, in my opinion, but for the objectives of the visual story, it makes sense to visualise as a streamgraph.

Conflicting opinions were given on which method was appropriate for the streamgraph (there was no argument about the underlying visualisation used) - some stated that centering of streamgraph was not helpful for actually "anchoring" the magnitude to a fixed, visible line, so that magnitude between each group could be compared better. Others stated that the streamgraph centering is one of the main reasons for using a streamgraph and that it looks better centered.

Golden ratio does not look right for these juxtaposed graphs, which have the two young people age groups shown separately.

UT1 and UT2 achieved.

### Fuel prices

For fuel prices, we would need a line graph and there is no other alternatives I would be open to using. Maybe a stacked bar chart could work. But we have so few groups in comparison, and this data is focussed on numbers only. We only care about the fuel pricing and years, as well as fuel type. My dataset gives a weekly view of pricing which will give a nice looking graph, with "staggered, jagged peaks". To accentuate this further, I will not apply interpolation to the line, to smooth out the points from one another. I want the line to look similar the graphs you see for stock prices - without the candlesticks. (UT4)

Colour will distinguish the fuel types from each other and hover over will provide more detail for users. 

Reasoning for not using £0.00 instead of pence: it goes sub-penny for pricing, and this is how Petrol Stations/Gas Stations show pricing. Therefore, it will be left as is. Also, the dataset has data formatted this way already, so there are less modifications needed from original data sources.

For overall manufacturer pricing, I would use colour to double encode a line graph with the colour being applied to points on the line graph. This would make this simple graph look more appealing. (UT3)

### Used-car pricing

Bar charts could be useful, but I would just end up going to streamgraph. It just looks better. Sometimes, the stacked bars lead to its matching colour, and other times it doesn't. I didn't like the crime stats graph because it was hard to see the "flow" of changes from one year to the next. You could see it but not well enough - for me, personally.

Line chart preliminary visualisation shows me this is the way to go. Although, after showing it to other peers, they stated while they were able to identify the trend of manufacturers as a whole (UT 5), and compare each manufacturer against each other (UT6), it took them too long and was too messy. From the feedback, it was also unclear whether they managed to identify UT7, which makes this visualisation a fail. I was suggested to use a heatmap as it is filled with more (data) ink. While this goes against Tufte Minimalism of having the highest information density possible for ink used, I also need to make sure the graph is actually able to be understood and is genuinely appealing to look at. If the graph was able to grab my attention while designing it, with better colour usage, then it would surely be an improvement.

After a second viewing, peers stated it was easier to see a pattern and that you could see the prices increasing as you went toward the top right corner.

They could still recognise UT5 and UT6, with UT7 now able to be discerned from the visualisation.

### Vauxhall mileage and listing counts

Mileage and price could be a bar chart with binning but I feel a line graph is better. I think for this specific one, I will just use a basic line graph and leave it as is. Peer viewing stated that the trend is easy to see, so I will leave it at that for this one. This one was quite hard to try to find an alternative for but it was perceived well with UT8 and partial UT9. I consider it partial as I would want to reinforce and guarantee it with another visualisation.

A bar chart was chosen for the mileage average for each year. This, allows users to see mileage changing with each year (UT9) as well as using colouring to make a single bar red, to indicate the peak of the Vauxhall model years with the highest mileages (UT10). Coupled with a line graph superimposed on top, this would just allow users to see which years are most common to see. This way, we can sort of expect a which mileages are the most common to see. 

Due to superimposing, it could make it hard to read, but from a smaller peer viewing, it was deemed well enough to understand.

### Fuel economy

Bar charts make the most sense, on the y axis. This is best, as a line graph was too cluttered, therefore, it made no sense to use line graph. I felt the need to use bar charts again, to vary graph usage. It should be landscape and show bars going horizontally, showing Vauxhall models and fuel economy (MPG) (UT11).

Using colouring to differentiate fuel type allows users to see how Diesels are better for MPG. (UT12) 

##### Final vehicle comparison

A final radial graph with hover functionality for more detailled information the 4 finalised listings would be appropriate.

It would be similar to statistics graphs used in some games, which younger people would be able to relate to and understand better. Colouring allows for differentiating each car from one another. (UT13)

Variables had to be normalised to reduce clustering, which would just make the radial chart useless for comparisons against the smaller subgroup cars. However, it does take away some anchoring to a zeroed origin, which was a similar issue brought up for the ntsdata - the travelling streamgraph. This is not a major issue though as clustering is significantly harder to work with for conveying information to the user.

A small vehicle sumamry was given, as to why these 4 vehicles were selected and chosen for the radial graph and what niches they may cover.

## Preliminary Sketches

![](sketches/image39%20(1).jpeg)
![](sketches/image39%20(2).jpeg)
![](sketches/image39.jpeg)
![](sketches/image40%20(1).jpeg)
![](sketches/image40%20(2).jpeg)
![](sketches/image40%20(3).jpeg)
![](sketches/image40.jpeg)
![](sketches/image41%20(1).jpeg)
![](sketches/image41%20(2).jpeg)
![](sketches/image41.jpeg)

## Rationale for Final Design

### Visual Encoding

Munzner (2015) and Mackinlay (1986) helped my choice of visual encodings, especially when deciding the best way to represent quantitative and categorical data. Ware (2021) also guided me on how colour, position and shape could influence users in identifying key patterns at a glance.

### Colour and Stacking

Brewer, Hatchard and Harrower (2003) helped me use colour to distinguish groups and indicate differences in magnitude. Byron and Wattenberg (2008) informed my understanding of the aesthetic benefits and limitations of center-stacked graphs.

### Visual Comparison and Minimalism

Gleicher et al. (2011) informed me of comparing individual vehicles, and Tufte (2001) influenced my decisions about removing markers and axes to reduce visual clutter and making effective use of space on a graph.

### Interactivity

Shneiderman (1996) and Satyanarayan et al. (2017) influenced my usage of interactivity which allows users to gain further insight by probing individual values through hovering.

### Narrative Structure

Wood, Kachkaev and Dykes (2019) informed my understanding of how the narrative around the graphs works to guide users through the progression of a visual story.

## GenAI Disclosure

### Claude

1. **Radial Chart Code**
I used Claude to assist in rewriting parts of the radial chart code. For example, specific models were not rendering correctly, so Claude searched the dataset and returned a filter to use, to pick a new model. I also asked Claude about normalising the ranges better, as it would not be easy to select certain points; I was struggling to select them so I needed to change this for users. It suggested a function called normaliseFixed. This allowed me to change the shape of the polygons of each finalised car lisitng chosen, to aid users in reading the data better, and for accessibility of hovering over the datapoints. Some issues were caused by differing elm-vegalite version, so some changes had to be modified. The code was adjusted and tweaked to suit the design I wanted once used from Claude.

2. **Finding Data Sources**
I used Claude to find the travel data and fuel prices, as I had spoken to others who stated they used multiple datasets in their Visual Story. Claude searched for sources and compiled them into a final summary (the National Travel Survey (nts dataset), weekly fuel prices (fuel price dataset)).

### ChatGPT

1. **Read Documentation**
I asked for assistance to read through documentation and return the code for centering an area graph on the y axis to create a streamgraph. It returned to me the code which was pStack stCenter.

2. **Superimposing a Line Graph and a Bar Graph**
I asked for assistance with overlaying two graphs I had, to save graphs used, as it might make the user feel overwhelmed reading too many graphs consecutively. So it presented to me code for overlaying my two initial line and bar graphs, which were then merged for **"Vauxhall Mileage Peaks - Vauxhall Listings Peaks"**. I did not allow it to change the vision for the underlying layout or specification for the graph, making sure it only was allowed to provide assistance on merging the two graphs, which it showed me how to do.

Generative AI was not used to read, write or format bodies of text, the written story, nor were suggestions given on how to arrange, list or modify each Research Question. Suggestions were also not given on what graphs to use, modify, add or remove from the visual story. The focus of usage was narrow - set to a user specified task with success outlines given before data was given, to ensure model knew what was appropriate for modification and what was not.

{(references|}

**Brewer, C., Hatchard, G. and Harrower, M.** (2003) [ColorBrewer in print: A catalog of color schemes for maps.](http://tinyurl.com/yb6zcldg) _Cartography and Geographic Information Science_, 30(1), pp.5-32

**Byron, L. and Wattenberg, M.** (2008) [Stacked graphs – geometry and aesthetics.](http://leebyron.com/streamgraph/stackedgraphs_byron_wattenberg.pdf) _IEEE Transactions on Visualization and Computer Graphics_, 14(6), pp.1245-1252.

**Gleicher, M., Albers, D., Walker, R., Jusufi, I., Hansen, C. and Roberts, J.** (2011) [Visual comparison for information visualization](https://go.exlibris.link/GRVzHyPn). _Information Visualization_ 10(4), pp.289-309.

**Mackinlay, J.** (1986) [Automating the design of graphical presentations of relational information](https://dl.acm.org/doi/10.1145/22949.22950), _ACM Transactions on Graphics_, 5(2) pp.110-141

**Munzner, T.** (2015) Chapter 5: _Marks and Channels_, pp.94-115 in [Visualization Analysis and Design](https://go.exlibris.link/9jMy6fQG), CRC Press

**Satyanarayan, A., Moritz, D., Wongsuphasawat, K. and Heer, J.** (2017) [Vega-Lite: A Grammar of Interactive Graphics](https://files.osf.io/v1/resources/mqzyx/providers/osfstorage/5be5e643d354e900197998bd?action=download&version=1&direct&format=pdf). _IEEE Transactions on Visualization and Computer Graphics_, 23(1), pp.341-350.

**Shneiderman, B.** (1996) [The eyes have it: A task by data type taxonomy for information visualization](https://drum.lib.umd.edu/bitstream/handle/1903/5784/TR_96-66.pdf), _Proceedings of the IEEE Symposium on Visual Languages_, pp.336-343.

**Tufte, E.** (2001) [The Visual Display of Quantitative Information](https://go.exlibris.link/HRpwwyBl), Graphics Press.

**Ware, C.** (2021) [Information Visualization: Perception for Design](https://go.exlibris.link/MqVhLW9Y), London: Morgan-Kaufmann

**Wood, J., Kachkaev, A. and Dykes, J.** (2019) [Design exposition with literate visualization](https://openaccess.city.ac.uk/20081). _IEEE Transactions on Visualization and Computer Graphics_, 25(1) pp.759-768.

{|references)}
