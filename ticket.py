"""
Ticket Module - Defines Ticket class for parking sessions.
"""

import datetime

class Ticket:
    """Class representing a parking ticket."""
    
    def __init__(self, plate_number, spot_number, hours_parked):
        """
        Initialize a parking ticket.
        
        Args:
            plate_number (str): Vehicle license plate number
            spot_number (int): Assigned parking spot number
            hours_parked (float): Duration of parking in hours
        """
        self.plate_number = plate_number
        self.spot_number = spot_number
        self.hours_parked = hours_parked
        self.entry_time = datetime.datetime.now()
        self.ticket_number = self.generate_ticket_number()
        
    def generate_ticket_number(self):
        """Generate a unique ticket number."""
        timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        return f"TKT-{timestamp}-{self.plate_number[:4]}"
    
    def calculate_fee(self, rate_per_hour, hours=None):
        """
        Calculate parking fee.
        
        Args:
            rate_per_hour (float): Fee per hour
            hours (float, optional): Duration in hours. Defaults to self.hours_parked.
            
        Returns:
            float: Calculated fee
        """
        if hours is None:
            hours = self.hours_parked
            
        # Minimum charge: 1 hour
        if hours < 1:
            hours = 1
            
        # Apply discount for long-term parking (more than 5 hours)
        if hours > 5:
            fee = hours * rate_per_hour * 0.9  # 10% discount
        else:
            fee = hours * rate_per_hour
            
        return round(fee, 2)
    
    def get_duration(self):
        """
        Calculate parking duration.
        
        Returns:
            float: Duration in hours
        """
        current_time = datetime.datetime.now()
        duration = (current_time - self.entry_time).total_seconds() / 3600
        return round(duration, 2)
    
    def __str__(self):
        """String representation of ticket."""
        return f"Ticket {self.ticket_number}: {self.plate_number} at Spot {self.spot_number}"