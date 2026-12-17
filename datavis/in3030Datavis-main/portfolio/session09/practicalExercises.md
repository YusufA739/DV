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
| Node-link diagram              | _your answer here_ | _your answer here_ |
| Matrix view                    | _your answer here_ | _your answer here_ |
| Sankey diagram                 | _your answer here_ | _your answer here_ |
| OD Map (grid map of grid maps) | _your answer here_ | _your answer here_ |

### 2. Co-authorship Insights

Reviewing the various representations of the giCentre co-authorship visualizations, identify the three most useful insights you've gained. Briefly identify which visualization(s) led to the insight and how it did.

- Insight 1: _your answer here_
- Insight 2: _your answer here_
- Insight 3: _your answer here_

---