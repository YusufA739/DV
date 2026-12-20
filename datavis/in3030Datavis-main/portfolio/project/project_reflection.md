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

\*List **_all_** user tasks from your project proposal. If some tasks have changed, you **must** provide a rationale here for the change.\*

## Design Alternatives

_Briefly reflect on design options you considered to cater to your users' tasks._

## Preliminary Sketches

_Include at least three manually drawn sketches to show alternatives you considered._

## Rationale for Final Design

_Explain your rationale for the choices you ended up making in your final visual narrative. **IMPORTANT:** You must cite relevant literature or coursework material to support your choices._

## GenAI Disclosure

Claude was used to help fix errors in the code of select graphs and to search for datasets.

1. **Radial chart code.** I used Claude to assist in rewriting parts of the radial chart code. For example, specific models were not rendering correctly, so Claude searched the dataset and returned a filter to use, to pick a new model. I also asked Claude about normalising the ranges better, as it would not be easy to select certain points; I was struggling to select them so I needed to change this for users. It suggested a function called normaliseFixed. This allowed me to change the shape of the polygons of each finalised car lisitng chosen, to aid users in reading the data better, and for accessibility of hovering over the datapoints. Some issues were caused by differing elm-vegalite version, so some changes had to be modified. The code was adjusted and tweaked to suit the design I wanted once used from Claude.

2. **Finding data sources.** I used Claude to find the travel data and fuel prices, as I had spoken to others who stated they used multiple datasets in their Visual Story. Claude searched for sources and compiled them into a final summary (the National Travel Survey (nts dataset), weekly fuel prices (fuel price dataset)).

Generative AI was not used to read, write or format text, nor were suggestions given on how to arrange or list each Research Question, or what graphs to use. No suggestions were given on what Research Questions to cover.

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
