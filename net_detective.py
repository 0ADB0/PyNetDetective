import scapy.all as scapy
import argparse
import requests
import time
import sys

def get_arguments():
    parser = argparse.ArgumentParser(description="PyNetDetective - Wi-Fi/LAN Device Scanner")
    parser.add_argument("-t", "--target", dest="target", help="Target IP / IP range (e.g. 192.168.1.1/24)", required=True)
    return parser.parse_args()

def get_mac_vendor(mac_address):
    url = f"https://api.macvendors.co/v1/lookup/{mac_address}"
    try:
        response = requests.get(url, timeout=2)
        if response.status_code == 200:
            return response.json()['result']['company']
        else:
            return "Unknown Vendor"
    except:
        return "Unknown (No Internet?)"

def scan(ip):
    print(f"[*] Scanning Network: {ip}")
    print("[*] Please wait, identifying devices...\n")
    
    # Create ARP Request
    arp_request = scapy.ARP(pdst=ip)
    # Create Ethernet Frame
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    # Combine them
    arp_request_broadcast = broadcast/arp_request
    
    # Send and Receive (srp returns two lists: answered and unanswered)
    answered_list = scapy.srp(arp_request_broadcast, timeout=1, verbose=False)[0]
    
    clients_list = []
    for element in answered_list:
        client_dict = {
            "ip": element[1].psrc, 
            "mac": element[1].hwsrc,
            "vendor": "Resolving..." 
        }
        clients_list.append(client_dict)
    
    return clients_list

def print_result(results_list):
    print(f"{'IP Address':<20} {'MAC Address':<20} {'Manufacturer'}")
    print("-" * 65)
    
    for client in results_list:
        vendor = get_mac_vendor(client['mac'])
        print(f"{client['ip']:<20} {client['mac']:<20} {vendor}")
        time.sleep(0.6)

def main():
    args = get_arguments()
    try:
        scan_result = scan(args.target)
        if not scan_result:
            print("[!] No devices found. Check your IP range or permissions.")
        else:
            print_result(scan_result)
            print(f"\n[*] Scan completed. Found {len(scan_result)} devices.")
            
    except PermissionError:
        print("[!] Error: You need root/sudo privileges to run this tool.")
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
        sys.exit()

if __name__ == "__main__":
    main()