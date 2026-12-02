
import pandas as pd
from final_project.host import Host
from final_project.place import Place


class City:
    """Manage the listings, hosts, and market simulation.

    Attributes:
        size: Number of cells along each side of the grid.
        area_rates: Nightly rate ranges for each city area.
        step: Current month of the simulation.
        places: Listing objects indexed by place ID.
        hosts: Host objects indexed by host ID.
    """
    def __init__(self, size, area_rates):
        """Create a city with a grid size and rate ranges.

        Args:
            size: Number of cells along each side of the grid.
            area_rates: Minimum and maximum nightly rates for each area.
        """
        self.size = size
        self.area_rates = area_rates
        self.step = 0

    def initialize(self):
        """Create and store a Place and Host for every grid cell.

        Each listing is set up before its initial owner is created.
        """
        n = self.size

        places = [
            Place(place_id=x, host_id=x, city=self)
            for x in range(n * n)
        ]
        [place.setup() for place in places]
        self.places = places

        hosts = [
            Host(host_id=x, place=places[x], city=self)
            for x in range(n * n)
        ]
        self.hosts = hosts

    def execute_transactions(self,transactions):
        """Apply approved sales by transferring money and ownership.

        Update both hosts' funds and assets, the listing's owner, and its
        sale-price history for the current step.
        """
        for t in transactions:
            buyer= self.hosts[t["buyer_id"]]
            seller= self.hosts[t["seller_id"]]
            place= self.places[t["place_id"]]
            buyer.profits = buyer.profits - t["bid_price"]
            seller.profits = seller.profits + t["bid_price"]
            buyer.assets.add(place.place_id)
            seller.assets.remove(place.place_id)
            place.host_id = buyer.host_id
            place.price[self.step] = t["bid_price"]
    
    def approve_bids(self,bids):
        """Approve bids in descending order of their spread.

        A host may buy at most one listing, and each listing may be sold
        only once per simulation step.

        Args:
            bids: All bids submitted during the current step.

        Returns:
            The approved bid dictionaries.
        """
        if not bids:
            return []
        # Prioritize bids with the largest spread.
        df= pd.DataFrame(bids).sort_values("spread", ascending=False)
        approved = []
        used_buyers = set()
        used_places =set()
        for bid in df.to_dict("records"):
            if bid["buyer_id"] in used_buyers:
                continue
            if bid["place_id"] in used_places:
                continue
            approved.append(bid)
            used_buyers.add(bid["buyer_id"])
            used_places.add(bid["place_id"])
        return approved
    
    def clear_market(self):
        """Collect host bids and execute approved transactions.

        Returns:
            The transactions completed during this step.
        """
        bids = []
        for host in self.hosts:
            bids.extend(host.make_bids()) 
        transactions = self.approve_bids(bids)
        if transactions:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        """Advance the simulation by one monthly step.

        Update the step number, place occupancy, and host profits before
        clearing the market.

        Returns:
            The transactions completed during this step.
        """
        self.step += 1 
        for place in self.places:
            place.update_occupancy()
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()
    