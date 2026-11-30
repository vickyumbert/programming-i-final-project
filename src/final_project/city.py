
import pandas as pd
from final_project.host import Host
from final_project.place import Place


class City:
    def __init__(self, size, area_rates):
        self.size = size
        self.area_rates = area_rates
        self.step = 0

    def initialize(self):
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
        """Transfer the money and ownership for all the approved transactions"""
        for t in transactions:
            buyer= self.hosts[t["buyer_id"]]
            seller= self.hosts[t["seller_id"]]
            place= self.places[t["place_id"]]
        # here we transfer the money and the ownership and record the sale in price history
            buyer.profits = buyer.profits - t["bid_price"]
            seller.profits = seller.profits + t["bid_price"]
            buyer.assets.add(place.place_id)
            seller.assets.remove(place.place_id)
            place.host_id = buyer.host_id
            place.price[self.step] = t["bid_price"]
    
    def approve_bids(self,bids):
        """Approve the bid, the highest one has priority"""
        if not bids:
            return []
     #most competitive bid first, we organize   
        df= pd.DataFrame(bids).sort_values("spread", ascending=False)

        #A list to put the approved bids
        approved = []
        #A set where we put the IDs of the buyers that have bought places in the month 
        used_buyers = set()
        #A set where we put the IDs of the places that have been bought in the month
        used_places =set()
        # A loopt to look at bids and decide if it's approved or not 
        for bid in df.to_dict("records"):
            # A buyer can purchase at most one place per iteration
            if bid["buyer_id"] in used_buyers:
                continue
            # A place can only be sold onece 
            if bid["place_id"] in used_places:
                continue
            #If the 2 filters are okay then the bid is approved
            approved.append(bid)
            used_buyers.add(bid["buyer_id"])
            used_places.add(bid["place_id"])
        return approved
    def clear_market(self):
        """Collect bids, approve them and execute the approved transactions."""
        #To collect the bids 
        bids = []
        for host in self.hosts:
            bids.extend(host.make_bids()) #with .extend we have a plain list
        #To have the approved list of bids that now is in transactions  
        transactions = self.approve_bids(bids)
        #To execute the transactions if they are approved 
        if transactions:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        """Advance the simulation by one month"""
        self.step += 1 #to pass to the next month from 0 to 1, then 2 and so on
        #we update the places occupancy of each place each month 
        for place in self.places:
            place.update_occupancy()
        #we update the profits of each host each month 
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()
    