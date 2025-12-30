##################################################################
# Lewis Goldenberg and David kim
#I pledge my honor that I have abided by the Stevens Honor System.
##################################################################
gloriousEvolution = {"ADD" : "0001" , "ADDI" : "0000",
                    "SUB" : "0011", "SUBI" : "0010",
                    "LDR" : "1001" , "LDRI" : "1000",
                    "STR" : "0101" , "STRI" : "0100"}
# opcodes

registers = {"X0" : "00", "X1" : "01", "X2" : "10" , "X3" : "11"}
#hardcoded registers

def gutter(smallprogram):
    instructions = []
    # this makes sure the line we are going to get are formatted correctly before messing with anything
    for line in smallprogram:
        if line == '': #base case if the line is empty
            continue
        else:
            line = line.strip() # to remove any spaces at the end or beginning
        guttedLines = line.split() # this should split the string into a list of items of the string
        instructions.append(guttedLines)
    return instructions

def assembler(program):
    binary = []
    segment = None
    textSeg = []
    dataSeg = []
    with open(program, 'r') as file:
        lines = file.readlines()
    # getStrings = gutter(lines)

    for line in lines:
        if line.strip() == ".text":
            segment = "text"
            continue
        if line.strip() == ".data":
            segment = "data"
            continue

        if segment == "text":
            textSeg.append(line)
        elif segment == "data":
            dataSeg.append(line)
    
    getStrings = gutter(lines)
    for instructions in getStrings:
        if len(instructions) < 1:
            continue
        
        opcode = gloriousEvolution.get(instructions[0])
        # print(opcode)
        if opcode == None:
            continue
        # print(opcode)
        # binary.append(opcode)
        if len(instructions) == 4:
            #op, xd, xn, xm
            Xd = registers.get(instructions[1].strip(",")) # takes out the comma from Xd,
            Xn = registers.get(instructions[2].strip(","))# takes out the comma from Xn,

            if instructions[3].isdigit():
                imm = format(int(instructions[3]), '06b') # makes imm to 6bit
                Xm = "00"
                pyke = opcode + Xd + Xn + Xm + imm

            else:
                Xm = registers.get(instructions[3].strip(","))
                imm = "000000"
                pyke = opcode + Xd + Xn + Xm + imm # concats the strings together
            # pyke = format(int(pyke,2), '016b')
            binary.append(pyke)

    # print("binary: " + str(binary))
    dataBin = []
    for data in dataSeg:
        if ": .int" in data:
            inte = data.split(": .int")
            value = int(inte[1].strip())  
            hexVal = format(value,"02x")
            dataBin.append(hexVal)
    hexadecimal = []
    for instruct in binary:
        hexAdd = hex(int(instruct, 2))[2:] 
        while len(hexAdd) < 4:  
            hexAdd = "0" + hexAdd
        hexadecimal.append(hexAdd)

    zeroFilled = ["0000"]*256
    for i in range(len(hexadecimal)):
        zeroFilled[i] = hexadecimal[i]

    with open('instructImage.txt', 'w') as file:
        file.write("v3.0 hex words addressed\n")
        for i in range(0,256,16):
            address = hex(i)[2:] 
            while len(address) < 2:
                address = address + "0"
            file.write(address + ": " + " ".join(zeroFilled[i:i +16]) + "\n")

    dataZeros = ["00"]*256
    for i in range(len(dataBin)):
            dataZeros[i] = dataBin[i]
            
    with open('dataImage.txt', 'w') as file:
        file.write("v3.0 hex words addressed\n")
        for i in range(0, 256, 16):
            address = hex(i)[2:] 
            while len(address) < 2:
                address = address + "0"
            file.write(address + ": " + " ".join(dataZeros[i:i +16]) + "\n")
    
assembler("demoProgram.txt")
    


    