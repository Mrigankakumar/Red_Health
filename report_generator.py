import json
from datetime import datetime

class ReportGenerator:
    def __init__(self):
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def generate_allocation_report(self, allocations, total_amount):
        report = {
            "timestamp": self.timestamp,
            "summary": {
                "total_amount": total_amount,
                "total_allocated": sum(a["assignedDiscount"] for a in allocations),
                "agent_count": len(allocations)
            },
            "allocations": allocations,
            "statistics": {
                "average_allocation": total_amount / len(allocations),
                "highest_allocation": max(a["assignedDiscount"] for a in allocations),
                "lowest_allocation": min(a["assignedDiscount"] for a in allocations)
            }
        }
        
        with open("allocation_report.json", "w") as f:
            json.dump(report, f, indent=2)
        return report