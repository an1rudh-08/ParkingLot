# Low-Level Design (LLD): Parking Lot System

A robust, object-oriented implementation of a Parking Lot system in Python, demonstrating key Low-Level Design principles and patterns.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Design Patterns](#design-patterns)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Usage](#usage)

## 📖 Overview
This project simulates a parking lot management system that handles vehicle entry, spot allocation, fee calculation, and exit processing. It is designed with scalability and extensibility in mind, adhering to **SOLID principles**.

## ✨ Features
- **Multiple Gate Support**: Dedicated `EntryGate` and `ExitGate` handling.
- **Spot Management**: Supports various spot types (`COMPACT`, `LARGE`, `TWO_WHEELER`).
- **Vehicle Compatibility**: different vehicles are automatically assigned to appropriate spots.
- **Dynamic Pricing**: Pluggable pricing strategies (e.g., `WeekdayPricingStrategy`).
- **Concurrency**: Thread-safe operations for spot allocation using locks.
- **Custom Exceptions**: Specialized error handling for full parking, duplicate entries, etc.

## 🧩 Design Patterns Used
- **Factory Pattern**: `SpotFactory` handles the creation of different parking spot types without exposing instantiation logic.
- **Strategy Pattern**: `PricingStrategy` allows easy swapping of fee calculation logic (e.g., Weekday vs Weekend rates).
- **Singleton / Registry (via `__init_subclass__`)**: Auto-registration of spot types to streamline the factory logic.
- **State Pattern (Implicit)**: Ticket status (`is_paid`, `active`) tracks the lifecycle of a parking session.

## 📂 Project Structure

```text
src/
├── enums/            # Enumerations (SpotType, VehicleType, GateType)
├── exceptions/       # Custom Exception classes
├── factories/        # Factory classes (SpotFactory)
├── models/           # Core Domain Models (Spot, Ticket, Vehicle, etc.)
├── services/         # Business Logic (ParkingLot, EntryGate, ExitGate)
├── strategies/       # Pricing and Payment Strategies
└── utils/            # Utilities (Logging, etc.)
main.py               # Entry point for the simulation
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9+

### Installation
1. Clone the repository:
   ```bash
   git clone <repository_url>
   ```
2. Navigate to the project directory:
   ```bash
   cd ParkingLot
   ```

## 🛠 Usage
Run the main simulation script to see the system in action:

```bash
python3 main.py
```

### Sample Output
```text
Starting Parking Lot Simulation...

--- Parking Vehicle ---
... services.EntryGate - INFO - [gate_id:1] Vehicle KA-01-AB-1234 arrived at Entry Gate.
... services.ParkingLot - INFO - Allocated spot 1 to vehicle KA-01-AB-1234
Vehicle parked successfully. Ticket ID: ...

--- Exiting Vehicle ---
... services.ExitGate - INFO - [gate_id:2] Vehicle KA-01-AB-1234 exiting...
... services.ParkingLot - INFO - Freed spot 1 from vehicle KA-01-AB-1234
Vehicle exited successfully.
```
