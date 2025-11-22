import random

# Cipher dictionary mapping characters to numerical values
cipher = {
    "A": 10, "E": 20, "I": 30, "O": 40, "T": 50,
    "AN": 60, "B": 61, "C": 62, "D": 63, "ED": 64,
    "EN": 65, "ER": 66, "F": 67, "G": 68, "H": 69,
    "HA": 70, "HE": 71, "IN": 72, "ION": 73, "J": 74,
    "K": 75, "L": 76, "M": 77, "N": 78, "ON": 79,
    "P": 80, "Q": 81, "R": 82, "RE": 83, "S": 84,
    "TH": 85, "U": 86, "V": 87, "W": 88, "X": 89,
    "Y": 90, "Z": 91, ".": 92, ",": 93, ":": 94,
    "/": 95, "$": 96, "-": 97, "L-F": 98, "SPC": 99,
    "F-L":59, "'":58
}

# WRITES the latest key to the file
def write_key(key:list):
    with open("key2.txt","w") as file:
        file.write("".join(key))
        print("key updated")

# READS the string key stored in file and returns key as list
def read_key():
    try:
        ret_str=""
        with open("key2.txt","r") as file:
            for line in file:
                ret_str+=line
        ret_list=[]
        for i in range(0,len(ret_str),2):
            ret_list.append(ret_str[i]+ret_str[i+1])
        return ret_list
    except Exception:
        raise FileNotFoundError("generate new key for first time")


# Generating reverse-cypher to allow backward translation of cypher to text
anti_cypher={value:key for key, value in cipher.items()}



#converts encrypted string into cypher form
def encryped_to_cypher(encrypted_text:str):
    key=read_key()
    just_enc=extract_key(encrypted_text)
    effective_key=key[:len(just_enc)]
    return(modulo_addition(just_enc,key))

def extract_key(enc_str:str):
    enc_list=[enc_str[i]+enc_str[i+1] for i in range(0,len(enc_str)-1,2)]
    location=int(enc_list[-1])
    new_key=enc_list[location:location+100]
    write_key(new_key)
    key_removed=enc_list[:location]+enc_list[location+100:len(enc_list)-1]
    print(enc_str)
    print(read_key())
    print(key_removed)
    return "".join(key_removed)

#performs decryption returns list
def modulo_addition(key:str,enc_str:str):

    key_str="".join(key)
    ret_str=""

    for i in range(0,len(enc_str)):
        enc_int=int(enc_str[i])
        key_int=int(key_str[i])
        if key_int+enc_int>=10:
            ret_str+=str(key_int+enc_int-10)
        else:
            ret_str+=str(key_int+enc_int)
    
    ret_list=[]
    for i in range(0,len(ret_str),2):
        ret_list.append(ret_str[i]+ret_str[i+1])
    
    return ret_list


#Function to convert cypher to text
def cypher_to_plain(cypher_text:list):
    num = cypher_text
    numbers = [int(n) for n in cypher_text]
    de_code = []
    convert=False
    for number in numbers:
        if number == 99:
            de_code.append(" ")
        elif not convert:
            if number==98:
                convert = True
            else:
                temp_num=anti_cypher.get(number)
                if temp_num is not None:
                    de_code.append(temp_num)
                else:
                    print("invalid number does not correspond with anything on cipher")
        else:
            if number==59:
                convert=False
            else:
                de_code.append(str(number))
    return "".join(de_code) 




    



        




msg=input("enter the encrypted message: ")
print(encryped_to_cypher(msg))














