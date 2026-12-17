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

# Session 9: Practical Exercises


{(task|} Please add answers to the following to your portfolio repo for session 9. This is the last of the continuous assessment exercises and is shorter than the others so you have time to devote to working on your datavis project, remembering to push regularly to the `project` folder of your repo. {|task)}

### 1. Comparison of Network Visualization Approaches

Considering the following techniques mentioned in the lecture, identify at least one advantage and disadvantage of each:

| Visualization Type             | Advantages         | Disadvantages      |
| ------------------------------ | ------------------ | ------------------ |
| Node-link diagram              | Groups are easier to see; node sizes and edge widths show how active a node is and how many repeated collaborations they have | hard to make sense of dense networks; layout changes the pattern or shape, and labels overlap |
| Matrix view                    | dense networks are clearer to read as there is no overlapping; cell size and colour makes collaboration easy to compare | specific pairs are harder to identify without row and col labels; less intuitive for showing the network’s shape |
| Sankey diagram                 | Showss each author’s collaboration across partners; band width makes the relative frequency of co-authored papers visible. | Many bands overlap and become difficult to trace in a dense network; the left-to-right arrangement can imply direction or flow even though co-authorship is mutual. |
| OD Map (grid map of grid maps) | Preserves geographic or grid-cell relationships while showing flows between locations; comparing origin and destination arrangements can reveal directional imbalance. | Takes time to learn and can be harder to read than a conventional map; colour is less precise for comparing flow magnitudes, and dense patterns remain complex. |

### 2. Co-authorship Insights

Reviewing the various representations of the giCentre co-authorship visualizations, identify the three most useful insights you've gained. Briefly identify which visualization(s) led to the insight and how it did.

- Insight 1: A small number of authors appear much more common than the rest. The author publication-count bars make this uneven distribution easy to compare directly.
- Insight 2: Authors with more papers tend to have more collaborators, although the relationship is not one-to-one. The log-scaled papers-versus-coauthors scatterplot shows the overall positive association as well as authors who fall above or below it.
- Insight 3: Collaboration strength is concentrated in particular pairs and groups rather than being uniform across the network. The weighted Gephi node-link view highlights strong repeated partnerships with thicker edges, while the reordered matrix makes dense groups and their boundaries easier to pick out.

---
