"""
Python Assignment: Mystery Delivery System
Company: FastBox

This program:
1. Reads JSON data from a file
2. Assigns packages to the nearest agent
3. Simulates package delivery
4. Calculates total distance traveled
5. Finds the most efficient agent
6. Saves report to report.json
"""

import json
import math


# ---------------------------------------------------
# Function to calculate Euclidean distance
# ---------------------------------------------------
def euclidean_distance(point1, point2):
    """
    Calculate distance between two points.

    Formula:
    sqrt((x2-x1)^2 + (y2-y1)^2)
    """

    x1, y1 = point1
    x2, y2 = point2

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


# ---------------------------------------------------
# Read JSON file manually
# ---------------------------------------------------
def load_data(filename):
    """
    Load and parse JSON file.
    """

    with open(filename, "r") as file:
        data = json.load(file)

    return data


# ---------------------------------------------------
# Assign package to nearest agent
# ---------------------------------------------------
def assign_packages(data):
    """
    Assign each package to nearest agent
    based on distance from agent to warehouse.
    """

    warehouses = data["warehouses"]
    agents = data["agents"]
    packages = data["packages"]

    assignments = {}

    for package in packages:

        warehouse_name = package["warehouse"]
        warehouse_location = warehouses[warehouse_name]

        nearest_agent = None
        minimum_distance = float("inf")

        # Find nearest agent
        for agent_name, agent_location in agents.items():

            distance = euclidean_distance(
                agent_location,
                warehouse_location
            )

            if distance < minimum_distance:
                minimum_distance = distance
                nearest_agent = agent_name

        # Store assignment
        if nearest_agent not in assignments:
            assignments[nearest_agent] = []

        assignments[nearest_agent].append(package)

    return assignments


# ---------------------------------------------------
# Simulate delivery process
# ---------------------------------------------------
def simulate_deliveries(data, assignments):
    """
    Simulate package deliveries.

    Distance calculation:
    Agent -> Warehouse
    Warehouse -> Destination
    """

    warehouses = data["warehouses"]
    agents = data["agents"]

    report = {}

    # Initialize report
    for agent in agents:
        report[agent] = {
            "packages_delivered": 0,
            "total_distance": 0,
            "efficiency": 0
        }

    # Process assignments
    for agent, package_list in assignments.items():

        total_distance = 0

        for package in package_list:

            warehouse_location = warehouses[package["warehouse"]]
            destination = package["destination"]
            agent_location = agents[agent]

            # Agent to warehouse distance
            distance_to_warehouse = euclidean_distance(
                agent_location,
                warehouse_location
            )

            # Warehouse to destination distance
            delivery_distance = euclidean_distance(
                warehouse_location,
                destination
            )

            # Total trip distance
            trip_distance = (
                distance_to_warehouse +
                delivery_distance
            )

            total_distance += trip_distance

        packages_count = len(package_list)

        # Efficiency = distance per package
        efficiency = (
            total_distance / packages_count
            if packages_count > 0 else 0
        )

        report[agent]["packages_delivered"] = packages_count
        report[agent]["total_distance"] = round(total_distance, 2)
        report[agent]["efficiency"] = round(efficiency, 2)

    return report


# ---------------------------------------------------
# Find best agent
# ---------------------------------------------------
def find_best_agent(report):
    """
    Best agent = minimum efficiency value
    (less distance per package)
    """

    best_agent = None
    best_efficiency = float("inf")

    for agent, details in report.items():

        if details["packages_delivered"] == 0:
            continue

        if details["efficiency"] < best_efficiency:
            best_efficiency = details["efficiency"]
            best_agent = agent

    return best_agent


# ---------------------------------------------------
# Save report to JSON file
# ---------------------------------------------------
def save_report(report, filename="report.json"):
    """
    Save final report to JSON file.
    """

    with open(filename, "w") as file:
        json.dump(report, file, indent=4)

    print(f"\nReport saved to {filename}")


# ---------------------------------------------------
# Main Program
# ---------------------------------------------------
def main():

    # Load data
    data = load_data("data.json")

    # Assign packages
    assignments = assign_packages(data)

    # Simulate deliveries
    report = simulate_deliveries(data, assignments)

    # Find best agent
    best_agent = find_best_agent(report)

    # Add best agent to report
    report["best_agent"] = best_agent

    # Display report
    print("\n========== DELIVERY REPORT ==========\n")

    for agent, details in report.items():

        if agent == "best_agent":
            continue

        print(f"{agent}")
        print(f"Packages Delivered : {details['packages_delivered']}")
        print(f"Total Distance     : {details['total_distance']}")
        print(f"Efficiency         : {details['efficiency']}")
        print("-" * 40)

    print(f"\nBest Agent: {best_agent}")

    # Save report
    save_report(report)


# Run program
if __name__ == "__main__":
    main()