import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as pt
import plotly.graph_objects as go
covid2 = pd.read_csv("WHO-COVID-19-global-data.csv")
print(covid2.info())
covid2["DateReported"] = pd.to_datetime(covid2["DateReported"])
print(covid2.info())
# covid3 = covid2.groupby("DateReported").sum()
# print(covid3.head())
# fig1 = go.Figure(data=[
#     go.Scatter(name = "Cumulative death", y = covid3["Cumulative_deaths"], x = covid3.index, line_color = "Red")
# ])
# fig1.update_layout(title = "Cumulative cases and deaths")
# fig1.write_html("top10CD.html", auto_open = True)
# fig2 = go.Figure(data=[
#     go.Scatter(name = "Cumulative cases", y = covid3["Cumulative_cases"], x = covid3.index, line_color = "Green")
# ])
# fig2.update_layout(title = "Cumulative cases and deaths")
# fig2.write_html("top10CC.html", auto_open = True)
# fig3 = go.Figure(data=[
#     go.Scatter(name = "New death", y = covid3["New_deaths"], x = covid3.index, line_color = "Red")
# ])
# fig3.update_layout(title = "New Deaths")
# fig3.write_html("top10ND.html", auto_open = True)
# fig4 = go.Figure(data=[
#     go.Scatter(name = "New cases", y = covid3["New_cases"], x = covid3.index, line_color = "Green")
# ])
# fig4.update_layout(title = "New Cases")
# fig4.write_html("top10NC.html", auto_open = True)
country = "Afghanistan"
covid3 = covid2[covid2["Country"]==country]
fig1 = go.Figure(data=[
     go.Scatter(name = "Cumulative death", y = covid3["Cumulative_deaths"], x = covid3["DateReported"], line_color = "Red")
 ])
fig1.update_layout(title = "Cumulative cases and deaths")
fig1.write_html("top10CD.html", auto_open = True)
fig2 = go.Figure(data=[
    go.Scatter(name = "Cumulative cases", y = covid3["Cumulative_cases"], x = covid3["DateReported"], line_color = "Green")
])
fig2.update_layout(title = "Cumulative cases and deaths")
fig2.write_html("top10CC.html", auto_open = True)