"""
Parking Lot Module - Manages parking spaces and availability.
"""

class ParkingLot:
    """Class to manage parking lot operations."""
    
    def __init__(self, total_spots=50):
        """
        Initialize parking lot with given number of spots.
        
        Args:
            total_spots (int): Total number of parking spots (default: 50)
        """
        self.total_spots = total_spots
        self.available_spots = total_spots
        self.spot_allocations = {}  # plate_number -> spot_number
        self.occupied_spots = set()  # set of occupied spot numbers
        
    def get_total_spots(self):
        """Return total number of parking spots."""
        return self.total_spots
    
    def get_available_spots(self):
        """Return number of available parking spots."""
        return self.available_spots
    
    def is_vehicle_parked(self, plate_number):
        """Check if a vehicle is currently parked."""
        return plate_number in self.spot_allocations
    
    def assign_spot(self, plate_number):
        """
        Assign a parking spot to a vehicle.
        
        Args:
            plate_number (str): Vehicle plate number
            
        Returns:
            int: Assigned spot number or None if no spots available
        """
        if self.available_spots <= 0:
            return None
        
        # Find first available spot
        for spot in range(1, self.total_spots + 1):
            if spot not in self.occupied_spots:
                self.spot_allocations[plate_number] = spot
                self.occupied_spots.add(spot)
                self.available_spots -= 1
                return spot
        
        return None
    
    def unassign_spot(self, plate_number):
        """
        Unassign a parking spot from a vehicle.
        
        Args:
            plate_number (str): Vehicle plate number
            
        Returns:
            int: Unassigned spot number or None if vehicle not found
        """
        if plate_number in self.spot_allocations:
            spot_number = self.spot_allocations[plate_number]
            del self.spot_allocations[plate_number]
            self.occupied_spots.remove(spot_number)
            self.available_spots += 1
            return spot_number
        
        return None
    
    def get_parked_vehicles(self):
        """
        Get dictionary of parked vehicles.
        
        Returns:
            dict: {plate_number: spot_number}
        """
        return self.spot_allocations.copy()