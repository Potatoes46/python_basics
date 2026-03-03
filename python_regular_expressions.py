import re

def extract_numbers(fl: str) -> float:  
    total = 0
    for line in fl:
        line = line.rstrip()
        nums = re.findall('[0-9]+', line)
        total += compute_sum(nums)
    # return total sum
    return total

def compute_sum(nums: list[str]) -> float:
    if len(nums) == 0: 
        return 0.0
    total = 0
    for num in nums:
        total += float(num)
    # return line sum    
    return total


def main():
    try:
        flname = input("Enter file name: ")
        fl = open(flname)
    except:
        print("File cannot be opened:", flname)
        return
    total_sum = extract_numbers(fl)
    print(total_sum)

if __name__ == "__main__":
    main()
