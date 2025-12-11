# from network_tool.boild_erorr_maseg import build_messege

class Validate_input:
    @staticmethod
    def is_4_octets(inp:str) -> tuple[bool, str | None ]:
        point=inp.count('.')
        if point != 3:
            return False, "The number of octets is incorrect (only 4 octets are needed)"
        else:
            return True, None
        
    @staticmethod
    def is_the_octet_value_correct(octets:str) -> tuple [bool, str | None]: 
        list_octet=octets.split(".")
        try:
            for octet in list_octet:
                if int(octet) < 0 or int(octet) >255:
                    return False, 'Invalid octet sum (must be from 0 to 255)'
                return True, None
        except:
            return False, 'The input in octets is incorrect (are octets just digits?)'
        return True, 'It is important to check that the condition of =is_the_octet_value_correct,...!!!'

        
    # @staticmethod 
    # def is_a_sequence_proper_mask(masc:str) -> tuple[bool, str | None ]:
    #     list_masc = masc.split(".")

    #     for octet in list_masc:
    #         fleg = True
    #         sum_i = 255
    #         for i in masc:
    #             if int(i) > fleg:
    #                     fleg -= False
    #             if fleg == True:
    #                 return True,None
    #             else:
    #                 return False,  " "
        



    @staticmethod
    def is_contains_only_numbers_and_dots(input:str) -> tuple[bool, str | None ]:
        for i in input:
            if i not in ['.','1','2','3','4','5','6','7','8','9','0']:
                return False, 'It does not contain only digits and periods (it should only contain , num or - .'
            return True, None
    

 
    @staticmethod
    def validation(input) -> tuple[bool, str | None ]:
        isvalidate= False
        messege = None

        test_if_is_4_octets, messege1 = Validate_input.is_4_octets(input)
        test_if_is_the_octet_value_correct, messege2 =   Validate_input.is_the_octet_value_correct(input)
        test_if_is_contains_only_numbers_and_dots, messege3 =   Validate_input.is_contains_only_numbers_and_dots(input)


        if (test_if_is_4_octets and
            test_if_is_the_octet_value_correct and
            test_if_is_contains_only_numbers_and_dots):
            isvalidate = True
        else:
            messege = build_messege(messege1, messege2, messege3)
            
        return isvalidate, messege
    



#######################################################################



################################################################



def get_network_address(ip:str, masc:str):

    #
    grup_size=[] #->   [1, 2, 4, 8, 16, 32, 64, 128]
    subnet_mask=[] #-> [255, 254, 252, 248, 240, 224, 192, 128]
    cdir3  = [] #->    [32, 31, 30, 29, 28, 27, 26, 25]
    cdir2=[]
    cdir1=[]
    cdir0=[]
    for i in range(8): 
        grup_size.append(2**i)
    for i in range(8):
        subnet_mask.append(256-grup_size[i])

    for i in reversed(range(25,33)):
        cdir3.append(i)

    for i in reversed(range(17,25)):
        cdir2.append(i)

    for i in reversed(range(9,17)):
        cdir1.append(i)

    for i in reversed(range(1,9)):
        cdir0.append(i)


    # print("grup_size: ", grup_size)
    # print("subnet_mas:", subnet_mask)
    # print('cidr3:     ',cdir3)
    # print('cidr2:     ', cdir2)
    # print('cidr1:     ', cdir1)
    # print('cidr0:     ', cdir0)







    
    


    list_ip = ip.split(".")
    list_masc = masc.split(".")
    # print(list_ip)
    # print(list_masc)



    #Revealing the divided mask:
    divided_octet = 0
    for num_octat in range(len(list_masc)):
        # print("len(list_masc) :", len(list_masc))# == 4
        # print("num_octat: ", num_octat)#-  0-3

        if int(list_masc[num_octat]) != 255:
            divided_octet = int(num_octat)
            break
        # print("divided_octet:", divided_octet)


    my_grup_size = grup_size[divided_octet]
    my_subner_mask= subnet_mask[divided_octet]
    # my_cidr is
    if divided_octet == 3:
        my_cidr = cdir3[divided_octet]
    elif divided_octet == 2:
        my_cidr = cdir2[divided_octet]
    elif divided_octet == 1:
        my_cidr = cdir1[divided_octet]
    elif divided_octet == 0:
            my_cidr = cdir0[divided_octet]

    
    counter=0
    my_all_grups = []
    while counter>255:
        counter+=my_grup_size
        my_all_grups.append(counter)

    
    grup=0
    for i in my_all_grups:
        if i > int(list_ip[divided_octet]):
            break
        grup = my_all_grups[i]
        # print("grup :", grup )




    network_address = ""
    for i in range(divided_octet):
        network_address+= list_ip[i]
        network_address+="."
    
    network_address+=str(grup)


    return network_address
    # print("network_address: ", network_address)

    
# get_network_address("192.168.10.130", '255.255.255.192')