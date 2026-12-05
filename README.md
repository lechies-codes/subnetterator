# subnetterator

A lightweight, zero-dependency Python CLI tool for breaking down IPv4 networks into subnets. 

## Features

- **Classful IPv4 Validation:** Automatically identifies valid Class A, B, and C network addresses and assigns their default prefixes (`/8`, `/16`, `/24`).
- **Complete Subnet Details:** Outputs each subnet's network address, subnet mask, broadcast address, and usable host range.
- **Zero External Dependencies:** Runs purely on Python's standard library (`ipaddress`, `math`).

## Requirements

- Python 3.13+

## Usage

Clone the repository and run the script directly:

```bash
git clone [https://github.com/lechies-codes/subnetterator.git](https://github.com/lechies-codes/subnetterator.git)
cd subnetterator
python subnetterator.py
