from core.utils import check_ip_and_subnet_mask , creating_an_output_file,checing_ip_address,checing_subnet_mask_address

def main() -> None:
    list_of_ip_and_mask_to_get_info = [
        {"IP":"192.168.10.130","Mask":"255.255.255.192"},
        {"IP":"172.16.45.200","Mask":"255.255.240.0"},
        {"IP":"10.50.200.7","Mask":"255.240.0.0"}
    ]
    for address in list_of_ip_and_mask_to_get_info:
        if checing_ip_address(address["IP"]) and checing_subnet_mask_address(address["Mask"]):
           creating_an_output_file(address["IP"],address["Mask"]) 
        else:
            ip_and_mask = check_ip_and_subnet_mask()
            creating_an_output_file(ip_and_mask[0],ip_and_mask[1])
    return None

if __name__ == "__main__":
    main()    

