import sys
import re

def main():
    argvs = sys.argv
    if len(argvs) == 2:
        filename = argvs[1]
        with open(filename, 'r') as file:
            codes = file.readlines()
            codes = [re.sub('\n', '', code) for code in codes]
            parsingCode(codes)

def parsingCode(code):
    park = []
    location = 0
    for sz in range(256):
        park.append(0)
    for line in code:
        for zf in line:
            if zf == '>':
                location += 1
                if location > 255:
                    location = 0
            elif zf == '+':
                park[location] += 1
                if park[location] > 255:
                    park[location] = 0
            elif zf == '-':
                park[location] -= 1
                if park[location] < 0:
                    park[location] = 255
            elif zf == '.':
                print(park[location])



if __name__ == "__main__":
    main()
