class Host:
    """Owner of one or more places (listings) in the city.

    Attributes:
        host_id: unique identifier of the host.
        city: the City the host belongs to.
        profits: funds available to the host (income not yet spent).
        area: area (0-3) of the host's initial place.
        assets: set with the place_id of every place the host owns.
    """

    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = set([place.place_id])

    def update_profits(self):
        """Add this month's income from every owned place to the profits.

        Monthly earnings of a place = nightly rate * occupancy (days).
        """
        for pid in self.assets:
            place = self.city.places[pid]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        """Return a list of bids for neighbouring places not yet owned.

        A bid is made for every opportunity whose last asking price
        is affordable with the current profits.
        """
        # Neighbours of any owned place that the host does not own yet
        opportunities = set()
        for pid in self.assets:
            opportunities.update(self.city.places[pid].neighbours)
        opportunities -= self.assets

        bids = []
        for pid in opportunities:
            place = self.city.places[pid]
            # Most recent sale price = value at the latest step
            ask_price = place.price[max(place.price)]
            if self.profits >= ask_price:
                bids.append({
                    'place_id': pid,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    # Original rule: the buyer offers all of its funds
                    'bid_price': self.profits,
                    # Modified rule: the buyer offers the asking price
                    # 'bid_price': ask_price,
                })
        return bids
