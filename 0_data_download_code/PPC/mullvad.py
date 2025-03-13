import os
import subprocess
import random

server_list = [
    'pl-waw-ovpn-201', 'pl-waw-ovpn-202', 'pl-waw-wg-101', 'pl-waw-wg-102',
    'pl-waw-wg-103', 'pl-waw-wg-201', 'pl-waw-wg-202', 'de-fra-ovpn-001',
    'de-fra-ovpn-002', 'de-fra-ovpn-003', 'de-fra-ovpn-004', 'de-fra-ovpn-005',
    'de-fra-ovpn-006', 'de-fra-ovpn-101', 'de-fra-ovpn-102', 'de-fra-wg-001',
    'de-fra-wg-002', 'de-fra-wg-003', 'de-fra-wg-004', 'de-fra-wg-005',
    'de-fra-wg-006', 'de-fra-wg-007', 'de-fra-wg-008', 'de-fra-wg-009',
    'de-fra-wg-101', 'de-fra-wg-102', 'de-fra-wg-103', 'de-fra-wg-104',
    'de-fra-wg-105', 'de-fra-wg-106', 'de-fra-wg-301', 'de-fra-wg-302',
    'de-fra-wg-303', 'de-fra-wg-304', 'de-fra-wg-401', 'de-fra-wg-402',
    'de-fra-wg-403'
]
current_server = None

def changeVPN():
    while True:
        server = random.choice(server_list)
        if server != current_server:
            break
    print(server)
    result = subprocess.run(f"mullvad relay set location pl waw {server}", shell=True, capture_output=True, text=True)