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

# Session 1: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

## Q.2 Datavis Evaluation


![image for Q2](image.png)


1. Seeing numbers in a list makes it harder for some people to be able to see the pattern, or idea that is
trying to be shown to the viewer. By using a graph, with pictures (pictogram?), it allows the viewers to 
see how sizing differs even when the labels say the same thing, by using information they're already
familiar with (i.e.: the S, M and L sizing). Instead of showing the true inches measurement that every
size for a specific brand corresponds to, they show it using one person's sizing for different brands
(name was anonymised for privacy in original graph)

2. We can clearly see how each brand's sizing is being connected to one person's actual measurements, and
emphasis is given to how clothes from different brands with the same M size have differing levels of size,
even though one expects the sizing to be consistent across the board

3. The website allows users to set measurements to Shannon's measurements and then back to what the brands call M, with it being spaced out evenly by lettering (so each same letter lines up with the same one  from all the brands)

4. It allows users to gauge the idea that sizing for women in Singapore is done terribly, and that due to there being no standardisation, there is no control over what one brand can call Medium, and what another can call XS. We can see Cotton On XS is actually bigger than Uniqlo M.

5. It allows user to change the graph and that change, in how the sizes are spaced out highlights to users that sizing for clothes needs to be standardised in Singapore. This issue has been highlighted in womens clothing, and shows drasic sizing differences. This issue raises the question, for a non-Singaporean, whether this is issue affects all clothing. (which after research, it affects all clothing, however the degree to which it does needs to be measured further to see whether women's clothing is affected disproportionately or the same)



## Q.3 Bicycle Hires Visualization

```elm {v}
bikehireBarchart : Spec
bikehireBarchart =
    let
        data =
            dataFromUrl "https://gicentre.github.io/data/bicycleHiresLondon.csv"

        enc =
            encoding
                << position X [ pName "Month", pTemporal ]
                << position Y [ pName "NumberOfHires", pQuant ]
    in
    toVegaLite [ width 640, data [], enc [], bar [] ]
```

## Q.4 Creating a Scatterplot

```elm {v}
bikehireScatterChart : Spec
bikehireScatterChart =
    let
        data =
            dataFromUrl "https://gicentre.github.io/data/bicycleHiresLondon.csv"

        enc =
            encoding
                << position X [ pName "AvHireTime", pQuant ]
                << position Y [ pName "NumberOfHires", pQuant ]
    in
    toVegaLite [ width 640, data [], enc [], circle [] ]
```

## Q.5 Data Challenge

```elm {v}
brexitExit : Spec
brexitExit =
    let
        data =
            dataFromUrl "https://gicentre.github.io/data/euPolls3.json"

        

        enc =
            encoding
                << position X [ pName "Date", pTemporal ]
                << position Y [ pName "Percent", pQuant ]
                << color [mName "Answer", mNominal]
    in
    toVegaLite [
      width 640
      , data []
      , enc []
      , area [] ]
    
```
```markdown
The reasoning behind the graph is to not just show percent change, but the change in each group
with respect to the other groups. Due to what news articles describe as misinformation, we see that
the Brexit Stay Out is the largest group initially. However, we see that as time progresses, the
effects of Brexit are felt by the general public. This causes people to decice to eventually choose join.
We see that people are confused with Brexit, as there is a massive surge to no answer/don't know later in
the year of 2020, with people eventually joining Join, even if they migrated to Stay out from
no answer/don't know (This can be seen at Apr 2022).

I chose to show all 3 values, as some in favour of Brexit would state 50% Join means the reaminder want to
leave, however, we see the remaining 50% at the end of the time on the graph shows that majority want to
Join.

Overall, we see that the for some reason the general public as a wholeity want to Join the EU, or
rejoin the EU. We could make the assumption that for socioeconomic reasons, many want to rejoin,
especially as we hear about increasing unemployment rates over time or Brexit misinformation. However, it
isn't certain without any reasoning for voting collected.
```


## Q.6 Design Challenge

![Image that is hand-drawn](imagefor6.png)
