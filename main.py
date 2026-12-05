
"""PyLogWatch CLI application.

Author: Yug Patel
Email: yug.dev04@gmail.com
"""

__author__ = "Yug Patel"
__email__ = "yug.dev04@gmail.com"

import analyzer


def main():
    print("=== PyLogWatch ===")
    print(f"By {__author__} <{__email__}>")

    while True:
        print("\n--- Menu ---")
        print("1. Show all log entries")
        print("2. Count logs by level")
        print("3. Count ERROR logs")
        print("4. Count WARNING logs")
        print("5. Filter logs by level")
        print("6. Filter logs by date range")
        print("7. Export filtered logs")
        print("8.Report Summary")
        print("9. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            analyzer.log_status()

        elif choice == "2":
            print(analyzer.count_level())

        elif choice == "3":
            print("ERROR count:", analyzer.count_error_logs())

        elif choice == "4":
            print("WARNING count:", analyzer.count_warning_logs())

        elif choice == "5":
            level = input("Enter log level (INFO, ERROR, WARNING): ")
            filtered_logs = analyzer.filter_logs_by_level(level)
            print(filtered_logs)

        elif choice == "6":
            start_date = input("Enter start date (DD-MM-YYYY): ")
            end_date = input("Enter end date (DD-MM-YYYY): ")

            try:
                start = analyzer.pd.to_datetime(
                    start_date, format="%d-%m-%Y"
                )
                end = analyzer.pd.to_datetime(
                    end_date, format="%d-%m-%Y"
                )

                if start > end:
                    print("Error: Start date cannot be after end date.")
                else:
                    filtered_logs = analyzer.filter_logs_by_date_range(
                        start_date, end_date
                    )

                    if filtered_logs.empty:
                        print("No logs found in this date range.")
                    else:
                        print(filtered_logs)

            except ValueError:
                print("Invalid date! Please use DD-MM-YYYY format.")

        elif choice == "7":
            level = input("Which log level should be exported? ")
            filtered_logs = analyzer.filter_logs_by_level(level)
            analyzer.export_logs(filtered_logs)
            print("Export completed!")
        elif choice == "8":
            report = analyzer.generate_report()

            print("\n=== PyLogWatch Summary Report ===")
            print("Total logs:", report["total_logs"])
            print("INFO logs:", report["INFO"])
            print("WARNING logs:", report["WARNING"])
            print("ERROR logs:", report["ERROR"])
    
    
    
    
        elif choice == "9":
            print("Exiting PyLogWatch.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
