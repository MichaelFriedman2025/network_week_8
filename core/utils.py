from core.network_investigation import subnet_info

def checing_ip_address(ip:str) -> bool:
    if not check_the_len(ip):
        print("The IP address is less than 4 octets.")
        return False
    elif not check_if_isdigit(ip):
        print("The IP address contains a character that is not a number.")
        return False
    elif not check_validate_number_of_address(ip):
        print("The IP address contains an invalid number.")
        raise False
    else:
        return True

def checing_subnet_mask_address(subnet_mask:str) -> bool:
    if not check_the_len(subnet_mask):
        print("The IP address is less than 4 octets.")
        return False
    elif not check_if_isdigit(subnet_mask):
        print("The IP address contains a character that is not a number.")
        return False
    elif not check_validate_number_of_address(subnet_mask):
        print("The IP address contains an invalid number.")
        raise False
    elif not check_subnet_mask(subnet_mask):
        print("The netmask is invalid.")
    else:
        return True 

def check_while_ip_and_subnet_mask_is_correct() -> tuple:
    ip_input = input("please enter ip address: ") 
    while not checing_ip_address(ip_input):
        ip_input = input("please enter ip address: ") 
    subnet_mask_input = input("please enter a subnet mask: ") 
    while not checing_subnet_mask_address(subnet_mask_input):
        subnet_mask_input = input("please enter a subnet mask: ") 
    return (ip_input,subnet_mask_input)

def check_the_len(value:str) -> bool:
    parts = value.split(".")
    if len(parts) == 4:
        return True
    return False

def check_if_isdigit(value:str) -> bool:
    flag = True
    parts = value.split(".")
    for part in parts: 
        try:
            int(part)
        except:
            flag = False
            break 
    return flag

def check_validate_number_of_address(value:str) -> bool:
    flag = True
    parts = value.split(".")
    for part in parts: 
        part = int(part)
        if 0 > part or part > 255:
            flag = False
            break
    return flag

def check_subnet_mask(subnet_mask) -> bool:
    parts = subnet_mask.split(".")
    mask_in_binary = ""
    for part in parts:
        mask_in_binary += format(int(part),"08b")
    if "01" in mask_in_binary:
        return False
    return True

def creating_an_output_file(ip:str,mask:str) -> None:
    with open(f"subnet_info_{ip}_213289390.txt","w",encoding="utf-8") as f:
        f.write(subnet_info(ip,mask))
    return None
        
      

