import ipaddress
import math
import csv
import os


def validate_ip(ip):
    """Check whether the entered IPv4 address is valid."""
    try:
        return ipaddress.IPv4Address(ip)
    except ipaddress.AddressValueError:
        return None


def classify(ip):
    first_octet = int(str(ip).split(".")[0])
    if 1 <= first_octet <= 126:
        return "A"
    elif 128 <= first_octet <= 191:
        return "B"
    elif 192 <= first_octet <= 223:
        return "C"
    else:
        print("Unexpected Error")
        return None


def get_subnet_step(subnet):
    """Return (interesting_octet_1_to_4, magic_number) for an IPv4Network."""
    for idx, octet_mask in enumerate(subnet.netmask.packed, start=1):
        if octet_mask < 255:
            magic_number = 256 - octet_mask
            return idx, magic_number

    # Fallback
    return 4, 1


def sn_creator(ip, sn_count, ip_class):
    if ip_class == "A":
        default_prefix = 8
    elif ip_class == "B":
        default_prefix = 16
    elif ip_class == "C":
        default_prefix = 24
    else:
        print("Subnetting is only supported for IP Classes A-C")
        return
    borrowed_bits = math.ceil(math.log2(sn_count))
    new_prefix = default_prefix + borrowed_bits

    if new_prefix > 30:
        print("Not enough address space to create the requested subnets.")
        return

    print(f"Default Prefix: {default_prefix}")
    print(f"Borrowed Bits: {borrowed_bits}")
    print(f"New Prefix: {new_prefix}")

    network = ipaddress.IPv4Network(f"{ip}/{default_prefix}", strict=False)
    subnets = list(network.subnets(new_prefix=new_prefix))

    interesting_octet, magic_number = get_subnet_step(subnets[0])

    print("\nSN Details:")
    print(f"Network: {network}")
    print(f"Subnet Prefix: /{new_prefix}")
    print(f"Interesting Octet: {interesting_octet}")
    print(f"Magic Number/Incremental: {magic_number}")
    print(f"Requested Subnets: {sn_count}")
    print(f"Available Subnets: {len(subnets)}")

    for i, subnet in enumerate(subnets[:sn_count], start=1):
        print(f"\nSubnet {i}")
        print(f"Network Address: {subnet.network_address}")
        print(f"Subnet Mask: {subnet.netmask}")
        print(f"Broadcast Address: {subnet.broadcast_address}")

        hosts = list(subnet.hosts())

        if hosts:
            print(f"Useable Hosts: {hosts[0]} - {hosts[-1]}")

        else:
            print("Usable IP Range: No usable hosts")

    while True:
        try:
            choice = input("\nWould you like to create a csv file (y/n)?: ")
            if choice.lower() == "y":
                filename = input("\nEnter filename: ")
                with open(f"{filename}.csv", "w", newline="") as csvfile:
                    fieldnames = [
                        "Subnet #",
                        "Network Address",
                        "Useable Hosts",
                        "Broadcast Address",
                    ]
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    writer.writeheader()
                    for i, subnet in enumerate(subnets[:sn_count], start=1):
                        writer.writerow(
                            {
                                "Subnet #": i,
                                "Network Address": subnet.network_address,
                                "Useable Hosts": f"{hosts[0]} - {hosts[-1]}",
                                "Broadcast Address": subnet.broadcast_address,
                            }
                        )
                cwd = os.getcwd()
                print(f"{filename}.csv saved at {cwd}")
                print("\nExiting...")
                break
            elif choice.lower() == "n":
                print("Exiting...")
                break
            else:
                print("Unexpected input! Please select y/n")
                continue

        except ValueError:
            print("Unexpected input! Please select y/n")
            continue


def is_subnettable(ip):
    return not (
        ip.is_link_local
        or ip.is_multicast
        or ip.is_loopback
        or ip.is_reserved
        or ip.is_unspecified
    )


## Main
while True:
    input_ip = input("Enter IP: ")
    ip = validate_ip(input_ip)
    if ip is None:
        print("Invalid IP address! Please enter a valid IP address")
    elif not is_subnettable(ip):
        print(
            "Entered address is reserved or not subnettable. Please enter a Class A-C IP"
        )
        continue
    else:
        print("Entered address is subnettable.")
        break


ip_class = classify(ip)
print(f"Valid Class {ip_class} IP Address")

while True:
    try:
        sn_count = int(input("\nHow many subnets do you want to create?: "))

        if sn_count < 1:
            print("Please enter a non-zero positive number")
            continue
        elif sn_count == 1:
            print("Subnetting requires at least 2 created subnets")
            continue
        else:
            sn_creator(ip, sn_count, ip_class)
            break

    except ValueError:
        print("Invalid input! Please enter a whole number.")
        continue
