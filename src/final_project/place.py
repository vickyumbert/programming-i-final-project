import random

class Place:
    
    """Represent a listing in the city.

    Store its ID, owner, area, nightly rate, price history, and occupancy.
    """

    def __init__(self, place_id, host_id, city):
        """Initialize a listing with its ID, host, and city."""
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        """Set the listing's neighbours, area, rate, and initial price."""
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
        """Set monthly occupancy based on the rate relative to the area's average."""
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