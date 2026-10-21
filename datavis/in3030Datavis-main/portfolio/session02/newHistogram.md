---
follows: imdbRoot
---

My new histogram:

```elm {l v}
histogram : Spec
histogram =
    let
        cfg = 
            configure
                << configuration (coView [vicoStroke Nothing])
                << configuration ((coAxis [
                    axcoDomain False,
                    axcoGrid False,
                    axcoLabels True,
                    axcoTicks False,
                    axcoTitleFontSize 10
                ]))
                
        enc =
            encoding
                << position X [ pName "IMDB Rating", pBin []]
                << position Y [
                    pAggregate opCount,
                    pAxis [axValues (nums [ 500,1000, 0 ]),
                    axTitle ""
                    ]
                ]
                << color [
                    mName "IMDB Rating",
                    mOrdinal,
                    mLegend []
                    ]
    in
    toVegaLite [width 500, height (500 /1.62), cfg [], data, enc [], bar [] ]
```