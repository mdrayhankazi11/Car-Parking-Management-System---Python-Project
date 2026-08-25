from parking_system import ParkingSystem
from utils import clear_screen, print_header

def main():
    parking_system = ParkingSystem()
    
    while True:
        clear_screen()
        print_header("🚗 SMART PARKING MANAGEMENT SYSTEM 🚗")
        print("SDG 11: Sustainable Cities and Communities")
        print("-" * 50)
        print("1. 📝 Register New Vehicle")
        print("2. 🅿️ Park Vehicle")
        print("3. 🚗 Unpark Vehicle")
        print("4. 📊 View Parking Status")
        print("5. 💰 Calculate Parking Fee")
        print("6. 📈 View Revenue Report")
        print("7. 🔍 Search Vehicle")
        print("8. 🚪 Exit System")
        print("-" * 50)
        print("💡 Type 'clear' or 'cls' to clear screen")
        print("💡 Type 'exit' or 'quit' to exit")
        print("-" * 50)
        
        choice = input("Enter your choice (1-8): ").strip().lower()
        
        # Handle special commands
        if choice in ['clear', 'cls']:
            continue
        
        if choice in ['exit', 'quit', '8']:
            print("\n👋 Thank you for using Smart Parking System!")
            print("🌱 Remember: Efficient parking helps reduce carbon emissions!")
            break
        
        try:
            choice_num = int(choice)
        except ValueError:
            print("\n❌ Invalid input! Please enter a number or valid command.")
            input("\nPress Enter to continue...")
            continue
        
        if choice_num == 1:
            parking_system.register_vehicle()
        elif choice_num == 2:
            parking_system.park_vehicle()
        elif choice_num == 3:
            parking_system.unpark_vehicle()
        elif choice_num == 4:
            parking_system.view_parking_status()
        elif choice_num == 5:
            parking_system.calculate_fee()
        elif choice_num == 6:
            parking_system.view_revenue_report()
        elif choice_num == 7:
            parking_system.search_vehicle()
        else:
            print("\n❌ Invalid choice! Please enter a number between 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()

