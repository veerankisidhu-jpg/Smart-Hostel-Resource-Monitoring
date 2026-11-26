# Smart-Hostel-Resource-Monitoring
Name:V.Siva Sambhavi
Roll number:N26V01A0389
section:05 
# Smart Hostel Resource Monitoring System

## Project Description

The Smart Hostel Resource Monitoring System is a Python-based application designed to analyse electricity and water consumption in hostel rooms.

The system calculates room-wise resource charges, identifies rooms exceeding predefined consumption limits, and compares resource utilization across different hostel floors.

It helps hostel management monitor resource usage, identify excessive consumption, and encourage efficient utilization of electricity and water.

## Objectives

- Analyse electricity consumption room-wise.
- Analyse water consumption room-wise.
- Calculate electricity and water charges.
- Identify rooms exceeding consumption thresholds.
- Calculate floor-wise resource consumption.
- Compare resource utilization across floors.
- Identify the highest-consuming floors.
- Generate a hostel resource monitoring report.

## Technologies Used

- Python 3
- Variables and data types
- Arithmetic operators
- Conditional statements
- Nested dictionaries
- Loops
- Lists
- Functions
- Dictionary operations

## Resource Rates

| Resource | Rate |
|---|---|
| Electricity | Rs. 8 per kWh |
| Water | Rs. 0.05 per litre |

These rates are sample values and can be modified according to actual hostel billing rules.

## Consumption Thresholds

| Resource | Threshold per Room |
|---|---|
| Electricity | 150 kWh |
| Water | 500 litres |

A room is reported as exceeding its threshold when consumption is greater than the specified limit.

## Features

### 1. Room-Wise Monitoring

The program stores electricity and water consumption for every room and displays the resource usage.

### 2. Charge Calculation

Electricity charge:

Electricity Charge = Electricity Consumption × Electricity Rate

Water charge:

Water Charge = Water Consumption × Water Rate

Total room charge:

Total Charge = Electricity Charge + Water Charge

### 3. Threshold Violation Detection

The program checks whether a room exceeds the electricity or water consumption threshold.

If a room exceeds a threshold, the program reports the violation.

### 4. Floor-Wise Resource Analysis

The program calculates total electricity consumption, water consumption, and charges for each floor.

### 5. Resource Utilization Comparison

Floor-wise electricity utilization:

Electricity Utilization = (Floor Electricity Consumption / Total Hostel Electricity Consumption) × 100

Floor-wise water utilization:

Water Utilization = (Floor Water Consumption / Total Hostel Water Consumption) × 100

These percentages indicate each floor's contribution to the hostel's total resource consumption.

### 6. Highest Consumption Identification

The program identifies:

- Floor with the highest electricity consumption.
- Floor with the highest water consumption.

## Algorithm

1. Start the program.
2. Define electricity and water rates.
3. Define electricity and water consumption thresholds.
4. Store hostel resource data using nested dictionaries.
5. Initialize hostel and floor totals.
6. Traverse each floor using a loop.
7. Traverse each room within the floor.
8. Calculate electricity and water charges.
9. Check resource consumption thresholds.
10. Display room-wise consumption and charges.
11. Calculate floor-wise resource totals.
12. Calculate floor-wise utilization percentages.
13. Identify the highest-consuming floors.
14. Display the overall hostel summary.
15. Stop the program.

## How to Run

### Step 1: Install Python

Install Python 3 from:

https://www.python.org/

### Step 2: Save the Python file

Save the program as:

`hostel_monitoring.py`

### Step 3: Execute the program

Open the terminal or command prompt and run:

```bash
python hostel_monitoring.py
```

## Sample Output

```text
SMART HOSTEL RESOURCE MONITORING

Floor 1

Room: Room 101
Electricity: 120 kWh
Water: 400 litres
Electricity Charge: Rs. 960.00
Water Charge: Rs. 20.00
Total Room Charge: Rs. 980.00
Status: Normal Consumption

Room: Room 102
Electricity: 180 kWh
Water: 550 litres
Electricity Charge: Rs. 1440.00
Water Charge: Rs. 27.50
Total Room Charge: Rs. 1467.50
THRESHOLD VIOLATION: High Electricity, High Water

FLOOR-WISE RESOURCE SUMMARY

Floor 1
Electricity: 440 kWh
Water: 1400 litres
Total Charges: Rs. 3580.00
Electricity Utilization: 26.83%
Water Utilization: 26.28%

HOSTEL TOTAL SUMMARY
Total Electricity: 1640 kWh
Total Water: 5320 litres
Total Hostel Charges: Rs. 13306.00
Highest Electricity Consumption: Floor 2
Highest Water Consumption: Floor 2
```

## Conclusion

The Smart Hostel Resource Monitoring System demonstrates how Python programming can be used to monitor hostel electricity and water consumption.

It calculates resource charges, detects threshold violations, compares floor-wise utilization, and identifies high-consumption areas.

The project provides a simple foundation for improving hostel resource management and reducing unnecessary electricity and water usage.
