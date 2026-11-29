# TODO: Document
import random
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

for _ in range(180):# 180 months that are 15 years 
    transactions = city.iterate()
    if city.step % 30 == 0: #to see if it works in 6 lines 
         print(f"Mes {city.step}: {len(transactions)} compras este mes")
owners = {place.host_id for place in city.places}
print("Hosts que aún poseen algún piso:", len(owners))

# TODO: Iterations
# TODO: Requested graph
# plt.savefig("reports/graph1.png")
# plt.savefig("reports/graph2.png")


