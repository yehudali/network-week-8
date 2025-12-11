from network_tool.utils import *
from network_tool.boild_erorr_maseg import build_messege

def user_input():
    

    while True:
        ip = input('input ip: ')
        subnet_mask = input('subnet mask: ')

        isvalidate_ip, messege_ip =  Validate_input.validation(ip)
        isvalidate_mask, messege_mask = Validate_input.validation(subnet_mask)

        messege = build_messege(messege_ip, messege_mask)

        if isvalidate_ip and isvalidate_mask:
            return ip, subnet_mask
        else:
            print(messege)

if __name__ =="__main__":
    ip ,subnet_mask = user_input()
    network = get_network_address(ip,subnet_mask)
    ip_n=f'subnet_info_[{ip}]_[{326017761}].txt'
    with open(ip_n, 'a')as myfile:
        myfile.write(f"\n")
        myfile.write( f"Input IP: {ip}\n")
        myfile.write( f"Network Address: {network}\n")
        myfile.write( f"Network Address: {network}\n")
        myfile.write( f"Network Address: {network}\n")
        myfile.write( f"Network Address: {network}\n")





    

    