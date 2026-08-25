"""
Vehicle Module - Defines Vehicle class and related functionality.
"""

class Vehicle:
    """Class representing a vehicle in the parking system."""
    
    def __init__(self, plate_number, vehicle_type, owner_name, contact):
        """
        Initialize a vehicle object.
        
        Args:
            plate_number (str): Vehicle license plate number
            vehicle_type (str): Type of vehicle (Car, Van, etc.)
            owner_name (str): Name of vehicle owner
            contact (str): Contact number of owner
        """
        self.plate_number = plate_number
        self.vehicle_type = vehicle_type
        self.owner_name = owner_name
        self.contact = contact
        self.is_parked = False
        self.parking_history = []  # List of parking sessions
        
    def park_vehicle(self):
        """Mark vehicle as parked."""
        self.is_parked = True
        
    def unpark_vehicle(self):
        """Mark vehicle as unparked."""
        self.is_parked = False
        
    def add_parking_record(self, spot_number, hours, fee):
        """
        Add a parking record to vehicle history.
        
        Args:
            spot_number (int): Parking spot number
            hours (float): Duration in hours
            fee (float): Parking fee
        """
        record = {
            'spot_number': spot_number,
            'hours': hours,
            'fee': fee,
            'date': '2026-08-18'  # Could be replaced with actual date
        }
        self.parking_history.append(record)
        
    def get_total_parking_fee(self):
        """Calculate total parking fees for this vehicle."""
        return sum(record['fee'] for record in self.parking_history)
    
    def __str__(self):
        """String representation of vehicle."""
        return f"{self.plate_number} - {self.vehicle_type} ({self.owner_name})"