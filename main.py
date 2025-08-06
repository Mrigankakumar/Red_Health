import json
from engine import DiscountAllocator
from report_generator import ReportGenerator

if __name__ == "__main__":
    # Read config file
    with open("config.json") as f:
        config = json.load(f)
    
    # Get total amount to distribute
    total_amount = config["totalAmount"]
    
    with open("sample_input.json") as f:
        input_data = json.load(f)

    allocator = DiscountAllocator(config)
    # Use total amount from config
    allocations = allocator.allocate(total_amount, input_data["salesAgents"])

    # Generate allocation output
    with open("sample_output.json", "w") as f:
        json.dump({"allocations": allocations}, f, indent=2)

    # Generate detailed report
    report_generator = ReportGenerator()
    report = report_generator.generate_allocation_report(allocations, total_amount)
    
    print(f"Allocation complete. Total amount {total_amount} distributed.")
    print("Output written to sample_output.json")
    print("Detailed report written to allocation_report.json")