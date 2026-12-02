import random

class Place:
    
    """Represent one listing in the city simulation.

    Attributes:
        place_id: Unique identifier of the listing.
        host_id: Identifier of its current owner.
        city: City that contains this listing.
        neighbours: IDs of adjacent listings inside the grid.
        area: Quadrant of the city where the listing is located.
        rate: Nightly rate assigned to the listing.
        price: Sale-price history, indexed by simulation step.
        occupancy: Number of occupied days in the current month.
    """

    def __init__(self, place_id, host_id, city):
        """Store the listing's identifier, initial owner, and city."""
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        """Set the listing's neighbours, area, nightly rate, and initial price.

        The initial sale price is 900 times the nightly rate at step 0.
        """
        n = self.city.size
        x = self.place_id % n
        y = self.place_id // n

        neighbours = [
            (x - 1, y - 1), (x, y - 1), (x + 1, y - 1),
            (x - 1, y),                  (x + 1, y),
            (x - 1, y + 1), (x, y + 1), (x + 1, y + 1),
        ]

        self.neighbours = [
            j * n + i
            for i, j in neighbours
            if 0 <= i < n and 0 <= j < n
        ]

        if x < n / 2 and y < n / 2:
            self.area = 0
        elif x >= n / 2 and y < n / 2:
            self.area = 1
        elif x < n / 2 and y >= n / 2:
            self.area = 2
        else:
            self.area = 3
        min_rate, max_rate = self.city.area_rates[self.area]
        self.rate = random.randint(min_rate, max_rate)
        self.price = {0: 900 * self.rate}


    def update_occupancy(self):
        """Set monthly occupancy according to the rate's position in its area.

        Listings priced above the area average receive 5 to 15 occupied days;
        the others receive 10 to 20 days.
        """
        rates_in_area = [
            place.rate
            for place in self.city.places
            if place.area == self.area
        ]
        average_rate = sum(rates_in_area) / len(rates_in_area)

        if self.rate > average_rate:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)