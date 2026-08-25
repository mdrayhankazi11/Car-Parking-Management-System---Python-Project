"""
Parking System Module - Contains main system logic and operations.
"""

from parking_lot import ParkingLot
from vehicle import Vehicle
from ticket import Ticket
from utils import validate_input, get_valid_plate_number, get_valid_hours
import datetime

class ParkingSystem:
    """Main parking system class that manages all parking operations."""
    
    def __init__(self):
        """Initialize the parking system with default values."""
        self.parking_lot = ParkingLot()
        self.vehicles = {}
        self.tickets = {}
        self.total_revenue = 0.0
        self.parking_rate_per_hour = 3.00  # RM per hour
        
    def register_vehicle(self):
        """
        Register a new vehicle in the system.
        Demonstrates: User input validation, data storage
        """
        print("\n📝 REGISTER NEW VEHICLE")
        print("-" * 30)
        
        # Get vehicle plate number with validation
        plate_number = get_valid_plate_number()
        
        # Check if vehicle already registered
        if plate_number in self.vehicles:
            print(f"❌ Vehicle {plate_number} is already registered!")
            return
        
        # Get vehicle type
        print("\nVehicle Types:")
        print("1. 🚗 Car")
        print("2. 🚐 Van")
        print("3. 🚛 Truck")
        print("4. 🏍️ Motorcycle")
        
        vehicle_type_choice = validate_input("Select vehicle type (1-4): ", 1, 4)
        vehicle_types = {1: "Car", 2: "Van", 3: "Truck", 4: "Motorcycle"}
        vehicle_type = vehicle_types[vehicle_type_choice]
        
        # Get owner name
        owner_name = input("Enter owner name: ").strip()
        while not owner_name:
            print("❌ Owner name cannot be empty!")
            owner_name = input("Enter owner name: ").strip()
        
        # Get contact number
        contact = input("Enter contact number: ").strip()
        
        # Create and store vehicle
        vehicle = Vehicle(plate_number, vehicle_type, owner_name, contact)
        self.vehicles[plate_number] = vehicle
        
        print(f"\n✅ Vehicle {plate_number} registered successfully!")
        print(f"   Type: {vehicle_type}")
        print(f"   Owner: {owner_name}")
    
    def park_vehicle(self):
        """
        Park a vehicle in the parking lot.
        Demonstrates: Conditional statements, function calls, data management
        """
        print("\n🅿️ PARK VEHICLE")
        print("-" * 30)
        
        # Check available spots
        available_spots = self.parking_lot.get_available_spots()
        if available_spots <= 0:
            print("❌ Parking lot is full! Please try again later.")
            return
        
        # Get plate number
        plate_number = input("Enter vehicle plate number: ").upper().strip()
        
        # Check if vehicle is registered
        if plate_number not in self.vehicles:
            print(f"❌ Vehicle {plate_number} is not registered!")
            print("Please register the vehicle first (Option 1).")
            return
        
        # Check if vehicle is already parked
        if self.parking_lot.is_vehicle_parked(plate_number):
            print(f"❌ Vehicle {plate_number} is already parked!")
            return
        
        # Assign parking spot
        spot_number = self.parking_lot.assign_spot(plate_number)
        if spot_number is None:
            print("❌ No available spots!")
            return
        
        # Get parking duration
        hours = get_valid_hours()
        
        # Create ticket
        ticket = Ticket(plate_number, spot_number, hours)
        self.tickets[plate_number] = ticket
        
        # Update vehicle status
        self.vehicles[plate_number].park_vehicle()
        
        # Calculate fee
        fee = ticket.calculate_fee(self.parking_rate_per_hour)
        
        print(f"\n✅ Vehicle parked successfully!")
        print(f"   Spot Number: {spot_number}")
        print(f"   Hours: {hours}")
        print(f"   Fee: RM {fee:.2f}")
        print(f"   Available Spots: {self.parking_lot.get_available_spots()}")
    
    def unpark_vehicle(self):
        """
        Unpark a vehicle from the parking lot.
        Demonstrates: Data manipulation, conditional logic
        """
        print("\n🚗 UNPARK VEHICLE")
        print("-" * 30)
        
        plate_number = input("Enter vehicle plate number: ").upper().strip()
        
        # Check if vehicle exists
        if plate_number not in self.vehicles:
            print(f"❌ Vehicle {plate_number} not found!")
            return
        
        # Check if vehicle is parked
        if not self.parking_lot.is_vehicle_parked(plate_number):
            print(f"❌ Vehicle {plate_number} is not currently parked!")
            return
        
        # Process unparking
        spot_number = self.parking_lot.unassign_spot(plate_number)
        
        # Get ticket and update
        if plate_number in self.tickets:
            ticket = self.tickets[plate_number]
            fee = ticket.calculate_fee(self.parking_rate_per_hour)
            self.total_revenue += fee
            
            # Update vehicle status
            self.vehicles[plate_number].unpark_vehicle()
            
            # Remove ticket
            del self.tickets[plate_number]
            
            print(f"\n✅ Vehicle {plate_number} unparked successfully!")
            print(f"   Spot Number: {spot_number}")
            print(f"   Parking Fee: RM {fee:.2f}")
            print(f"   Available Spots: {self.parking_lot.get_available_spots()}")
        else:
            print("❌ Error: No ticket found for this vehicle!")
    
    def view_parking_status(self):
        """
        Display current parking status.
        Demonstrates: Data display, conditional logic
        """
        print("\n📊 PARKING STATUS")
        print("-" * 30)
        
        total_spots = self.parking_lot.get_total_spots()
        available_spots = self.parking_lot.get_available_spots()
        occupied_spots = total_spots - available_spots
        
        print(f"Total Spots: {total_spots}")
        print(f"Occupied Spots: {occupied_spots}")
        print(f"Available Spots: {available_spots}")
        print(f"Occupancy Rate: {(occupied_spots / total_spots * 100):.1f}%")
        
        print("\nParked Vehicles:")
        print("-" * 30)
        
        parked_vehicles = self.parking_lot.get_parked_vehicles()
        if not parked_vehicles:
            print("No vehicles currently parked.")
        else:
            print(f"{'Plate Number':<12} {'Spot':<6} {'Type':<12} {'Owner':<15}")
            print("-" * 50)
            for plate, spot in parked_vehicles.items():
                vehicle = self.vehicles.get(plate)
                if vehicle:
                    print(f"{plate:<12} {spot:<6} {vehicle.vehicle_type:<12} {vehicle.owner_name:<15}")
    
    def calculate_fee(self):
        """
        Calculate parking fee for a vehicle.
        Demonstrates: Mathematical operations, conditional logic
        """
        print("\n💰 CALCULATE PARKING FEE")
        print("-" * 30)
        
        plate_number = input("Enter vehicle plate number: ").upper().strip()
        
        if plate_number not in self.tickets:
            print(f"❌ No active parking ticket for {plate_number}")
            print("   Vehicle may not be parked or ticket not found.")
            return
        
        ticket = self.tickets[plate_number]
        hours = get_valid_hours()
        fee = ticket.calculate_fee(self.parking_rate_per_hour, hours)
        
        print(f"\n📋 Parking Fee Details:")
        print(f"   Vehicle: {plate_number}")
        print(f"   Duration: {hours} hours")
        print(f"   Rate: RM {self.parking_rate_per_hour:.2f}/hour")
        print(f"   Total Fee: RM {fee:.2f}")
    
    def view_revenue_report(self):
        """
        Display revenue report.
        Demonstrates: Data analysis, formatted output
        """
        print("\n📈 REVENUE REPORT")
        print("-" * 30)
        
        total_spots = self.parking_lot.get_total_spots()
        occupied_spots = total_spots - self.parking_lot.get_available_spots()
        active_parkings = len(self.tickets)
        
        print(f"Total Revenue: RM {self.total_revenue:.2f}")
        print(f"Active Parkings: {active_parkings}")
        print(f"Total Vehicles Registered: {len(self.vehicles)}")
        
        if self.total_revenue > 0:
            print(f"Average Revenue per Parking: RM {(self.total_revenue / max(1, len(self.tickets))):.2f}")
        
        print("\n🌱 Environmental Impact:")
        print(f"   - Reduced vehicle searching time")
        print(f"   - Lower carbon emissions")
        print(f"   - Better traffic flow management")
    
    def search_vehicle(self):
        """
        Search for a vehicle in the system.
        Demonstrates: Data searching, conditional logic
        """
        print("\n🔍 SEARCH VEHICLE")
        print("-" * 30)
        
        plate_number = input("Enter vehicle plate number to search: ").upper().strip()
        
        if plate_number in self.vehicles:
            vehicle = self.vehicles[plate_number]
            print(f"\n✅ Vehicle Found!")
            print(f"   Plate Number: {vehicle.plate_number}")
            print(f"   Type: {vehicle.vehicle_type}")
            print(f"   Owner: {vehicle.owner_name}")
            print(f"   Contact: {vehicle.contact}")
            print(f"   Status: {'Parked' if vehicle.is_parked else 'Not Parked'}")
            
            if vehicle.is_parked and plate_number in self.tickets:
                ticket = self.tickets[plate_number]
                print(f"   Spot Number: {ticket.spot_number}")
                print(f"   Hours Parked: {ticket.hours_parked}")
        else:
            print(f"❌ Vehicle {plate_number} not found in the system.")