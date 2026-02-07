def dashboard():
    print("""
    ===============================
       CYBER SECURITY DASHBOARD
    ===============================
    1. Simulate Brute Force Attack
    2. Simulate Port Scan
    3. View Logs
    4. Exit
    """)

while True:
    dashboard()
    choice = input("Select an option: ")

    if choice == "1":
        print("Running Brute Force Simulation...")
        import attacker.brute_force

    elif choice == "2":
        print("Running Port Scan Simulation...")
        import attacker.port_scan

    elif choice == "3":
        print("Showing Logs...")
        try:
            with open("logs/security.log", "r") as f:
                print(f.read())
        except FileNotFoundError:
            print("No logs yet.")

    elif choice == "4":
        print("Exiting... ")
        break

    else:
        print("Invalid choice ")
