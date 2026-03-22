from prettytable import PrettyTable

def format_output():
    print("--- Week 3: Post-processing & Final Result ---")
    
    # Mock extracted data for demonstration
    data = [
        ["Invoice Number", "INV-2024-001"],
        ["Date", "21-03-2026"],
        ["Total Amount", "$1,250.00"],
        ["Vendor", "LexiScan Solutions"]
    ]
    
    table = PrettyTable(["Entity Type", "Extracted Value"])
    for row in data:
        table.add_row(row)
    
    print(table)
    print("\n[✔] Final extraction completed successfully!")

if __name__ == "__main__":
    format_output()