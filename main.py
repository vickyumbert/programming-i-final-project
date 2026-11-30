

import random
import matplotlib.pyplot as plt
import pandas as pd
from final_project.city import City
random.seed(42)

area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450),
}

city = City(size=10, area_rates=area_rates)
city.initialize()
avg_sale_price = [] # average price of the places sold each month
for _ in range(180):# 180 months that are 15 years 
    transactions = city.iterate()
    if transactions:
        avg_sale_price.append(
            sum(t["bid_price"] for t in transactions) / len(transactions)
        )
    else:
        avg_sale_price.append(None)   # no sales this month

    if city.step % 30 == 0: #to see if it works in 6 lines 
         print(f"Mes {city.step}: {len(transactions)} compras este mes")
owners = {place.host_id for place in city.places}

#Wealth of each host = profits + latest price
wealth = []
for host in city.hosts:
     property_value = 0
     for place_id in host.assets:
          place= city.places[place_id]
          property_value = property_value + place.price[max(place.price)]
     wealth.append({"host_id":host.host_id, "area": host.area, "wealth": host.profits + property_value})    

df= pd.DataFrame(wealth).sort_values("wealth").reset_index(drop=True)
colors = { 0: "tab:blue", 1: "tab:green", 2: "tab:orange", 3: "tab:red"}
fig, ax = plt.subplots(figsize=(14, 6))
ax.bar(range(len(df)), df["wealth"],  color=[colors[area] for area in df["area"]])

ax.set_xlabel("Hosts (sorted by wealth)")
ax.set_ylabel("Wealth")
ax.set_title("Hosts wealth after 15 years (180 months)")

handles = [plt.Rectangle((0,0), 1, 1, color=c) for c in colors.values()]
ax.legend(handles, [f"Area {a}" for a in colors], title="Origin area")
plt.tight_layout()
plt.savefig("reports/graph1.png", dpi=150)
# plt.savefig("reports/graph2.png")

# --- graph2 ---
months = [m for m, p in enumerate(avg_sale_price, start=1) if p is not None]
prices = [p for p in avg_sale_price if p is not None]

fig2, ax2 = plt.subplots(figsize=(14, 6))
ax2.plot(months, prices, marker="o", linestyle="")
ax2.set_xlabel("Month")
ax2.set_ylabel("Average sale price")
ax2.set_title("Average sale price of traded places over time (original rule)")
plt.tight_layout()
plt.savefig("reports/graph2_v0.png", dpi=150)

