#!/usr/bin/env python3
"""Calculate error budget from observed request counts."""

import argparse
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.slo import error_budget, to_dict


def main():
    parser = argparse.ArgumentParser(description="Error budget calculator")
    parser.add_argument("--slo", type=float, default=99.9, help="SLO target percentage")
    parser.add_argument("--successful", type=int, required=True, help="Successful requests")
    parser.add_argument("--total", type=int, required=True, help="Total requests")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    result = error_budget(args.slo, args.successful, args.total)
    data = to_dict(result)

    if args.json:
        print(json.dumps(data, indent=2))
    else:
        print(f"SLO target:            {data['slo_target']}%")
        print(f"Observed availability: {data['observed_availability']}%")
        print(f"Error budget allowance:{data['error_budget_allowance_percent']}%")
        print(f"Error budget consumed: {data['error_budget_consumed_percent']}%")
        print(f"Error budget remaining:{data['error_budget_remaining_percent']}%")
        print(f"SLO status:            {data['slo_status']}")
        print(f"Total requests:        {data['total_requests']}")
        print(f"Failed requests:       {data['failed_requests']}")


if __name__ == "__main__":
    main()