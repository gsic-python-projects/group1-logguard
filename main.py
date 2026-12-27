# Shared menu. Already wired up. Change it together, through a pull request.
from loader import load_log, search_ip
from detector import find_attackers, possible_breaches
from report import show_summary, show_alerts, save_report

events, bad_count = load_log("data/auth_log.txt")

while True:
    print("\n=== LogGuard ===")
    print("1. Summary")
    print("2. Show security alerts")
    print("3. Search by IP address")
    print("4. Save report")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        show_summary(events, bad_count)
    elif choice == "2":
        show_alerts(find_attackers(events), possible_breaches(events))
    elif choice == "3":
        ip = input("IP address: ").strip()
        for event in search_ip(events, ip):
            print(event)
    elif choice == "4":
        save_report("output/security_report.txt", events, find_attackers(events), possible_breaches(events))
        print("Saved to output/security_report.txt")
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
