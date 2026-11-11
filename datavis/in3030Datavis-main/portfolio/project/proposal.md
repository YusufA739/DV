---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/proposal.yml
---

@import "../../lectures/css/datavis.less"

# Project Proposal

{(whoami|} {|whoami)}

{(task|}

You should complete this datavis project proposal by **Sunday 8th November, 5pm UK time** ensuring you have committed and pushed it to GitHub. Successful submissions by that time will be awarded up to **5 marks** towards your coursework assessment total.

{|task)}



{(questions|}

### Research Questions and User Tasks
---
#### Which manufacturer has the highest depreciation over time?

Compare the used-car price variation with manufacturer for their most popular model to determine which manufacturer depreciates most for their most popular car and which is most stable

#### Which manufacturer has the most stable price with mileage increase?

Manufacturer mileage and price correlation for each manufacturer for a chosen model. Determine if manufacturers have stable prices due to sought-after vehicles

#### Which manufacturer had the highest total price for sales for their most popular car?

Use a bar chart and show how each brand changes for their most popular car. Make a second graph which is also a bar chart, but this time showing the number of cars actually sold.

If we see a high bar for graph 1 and a low bar for graph 2 then we know that the average price per car for that brand's most popular car is high

Price per car is high if we see low bar then high bar

#### How does mileage relate to fuel type?

It would be interesting to see how fuel type differs between price. Diesels are known for having more maintenance compared to petrol. They produce a lot of soot, which can be burnt off by driving at higher speeds, although in doing so, the car becomes less efficient (see: Fd = 0.5 * ρ * Cd * A * v^2), so it wastes fuel. Manually cleaning is another way as well. For petrol cars, as the hydrocarbons are more solvent-like, so they would have less build up. They also operate under lower compression ratios, and therefore lower pressures.

Comparing fuel type and mileage for all cars would be best, using a bar chart as the data would be quantitative and ordinal. If the data was temporal and quant then a line graph would be more sensible. And finally, for a quant quant graph, scatter plot

#### Do diesels really have better mpg than petrol cars?

Compare mpg for diesel and petrol against advertised mpg for each car. Use a bar chart with colour for nicer looking graph. If hybrid is listed or electric, include them as well


## Design Alternatives

For the first question, a line graph would be useful to see trends in each model for each manufacturer. Using colour encoding for each manufacturer, it should make it easier to see the data clearer. Adding hover-over functionality would allow highlighting of one car brand and allow for comparisons to be made clearer. Time would be on x as its temporal and this leaves price on y axis

The next question could use line or scatter graph, with price on y axis and mileage on x axis. Using colour again for each manufacturer and using hover-over functionality would be best

Question 3 requires bar chart, as it utilises Ordinal and Quant. Using different colours would be useless for minimalism however double encoding makes the graph look nicer and more memorable. the y axis would have quant, while x axis has ordinal 

Question 4 would use a bar chart, with mpg being shown for each type aggregated over specific scopes, so either all the data, specific best mpg for each type and so on. A line graph could also show a view of the mpg compared against time for models of car and showing only the best at current day with that model's previous mpg would show us the development of each type over time, if it is getting better or worse. This would then allow us to predict whether a newer model would sit higher or lower than its competitor for fuel type
Some cars have alternative models with diesel instead of petrol. These would be the best for comparison as the least number of variables change over. This could be an alternative view for the dataset



---
{|questions)}



{(datasources|}


#### Dataset
---

I will use https://www.kaggle.com/datasets/adityadesai13/used-car-dataset-ford-and-mercedes/data this dataset on Kaggle to show whether the trends in data exist or not. This dataset contains many car manufactuers and models for each manufacturer. Some csv tables contain tax information as well.

It is a large dataset which makes it useful for comparing many used cars at once.

---

{|datasources)}




{(justification|}



#### Justification
---
This dataset and topic has been chosen due to current economic impacts of global events, causing fuel prices to increase. The used market for cars is usually the key way many people buy cars, therefore it has relevance for regular, ordinary people.

The questions and dataset together will allow users to gain insights into:
who makes the most stable-priced car - for resale value to reduce losses;
what fuel type is most efficient - for low running cost;
what fuel type needs more work done to the car over time - for long-term thinking users.

Economy cars are a very important subgroup of cars. This is even reflected in London's LEZ/ULEZ, its expansion outwards and the rise of cycling - see: Santander (Boris) Bikes, Lime Bikes and their clones, Bike Lanes.

After preliminary searches from Google, young people driving has dropped by a significant amount. Anecdotally, many people are not driving and are using alternative modes of transport instead - e-bikes ("leccys"), e-scooters and public transport. This could be attributed to the rise in prices for fuel and the used car markets increase in pricing. This will not be addressed alongside this dataset, as  the information is external to the dataset no trends will be visualised on this. It is not the key focus, however it will be targeting this audience (young people 16-25).

Using a visualisation of all of the above allows for insights without having to stare at a large dataset table, or manually sort the columns, all the encoding will be done beforehand and the data density for visual data is higher than flatfile or columnated data. Most people would be less informed or less likely to have time to research each individual question; they may believe their time is better spent elsewhere, which would be true. But, if this processing on the data is done, it reduces the cognitive load for discussing or understanding why these trends occur. It makes the data less cognitively selective of who is able to question it and think about it.

---



{|justification)}
