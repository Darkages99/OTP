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
    with open("key.txt","w") as file:
        file.write("".join(key))
        print("key updated")

# READS the string key stored in file and returns key as list
def read_key():
    try:
        ret_str=""
        with open("key.txt","r") as file:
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

# Function to generate a random key of specified length
def generate_key(length=100):
    key=[str(random.randint(10, 99)) for _ in range(length)]
    write_key(key)
    return key


#Function to convert TEXT TO CYPHER
def plain_to_cypher(text:str):
    text = text.upper()
    is_number = False
    code = []

    for char in text:
        if char == " ":
            code.append(str(cipher["SPC"]))                             #Handles speces
        
        elif char.isdigit():
            if not is_number:                   
                code.append(str(cipher["L-F"]))                         #Toggles letter to figure
                is_number = True
            code.append(str(int(char)))
        
        elif is_number and not char.isdigit() :
            code.append(str(cipher["F-L"]))                             #toggles figure to letter
            is_number=False
            mapped_code = cipher.get(char)
            if mapped_code is not None:                                 #if char in cypher, append to code
                code.append(str(mapped_code))
        
        else:
            mapped_code = cipher.get(char)
            
            if mapped_code is not None:
                code.append(str(mapped_code))
            
            else:
                print("character not found in cipher!")
            is_number = False
    
    return code

#translate CYPHER TO ENCRYPTED string
def cypher_to_encrypted(cypher_text:str):
    key=read_key()
    if len(cypher_text)>len(key):
        raise ValueError("cypher text too long")
    else:
        effective_key=key[0:len(cypher_text)]
        enc_str=(modulo_subtraction(cypher_text,effective_key))
        #new_key=generate_key()
        new=embed_key(enc_str)                                          #ADDS NEW KEY TO THE MESSAGE 
        return "".join(new) 


#performs encryption returns string
def modulo_subtraction(cypher:list,key:list):
    cypher_str="".join(cypher)
    key_str="".join(key)
    ret_val=""

    for i in range(0,len(cypher_str)):
        cy_int=int(cypher_str[i])
        key_int=int(key_str[i])

        if key_int>cy_int:
            cy_int+=10
        
        ret_val+=str(cy_int-key_int)

    return ret_val


def embed_key(enc_str:str):
    key=read_key()
    enc_list=[enc_str[i]+enc_str[i+1] for i in range(0,len(enc_str),2)]
    location=random.randint(0,len(enc_list))
    new_list=enc_list[0:location]
    new_list+=key
    new_list+=enc_list[location:]    
    new_list.append(str(location))
    return new_list

#key=generate_key()
plain="hello captain"
cypher_text=plain_to_cypher(plain)
encrypted=cypher_to_encrypted(cypher_text)
print(cypher_text)
print(encrypted)