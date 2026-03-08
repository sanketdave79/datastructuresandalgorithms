class Solution:
    def romanToInt(self, s: str) -> int:
        roman_map = {}
        roman_map["I"] = 1
        roman_map["V"] = 5
        roman_map["X"] = 10
        roman_map["L"] = 50
        roman_map["C"] = 100
        roman_map["D"] = 500
        roman_map["M"] = 1000
        roman_map["IV"] = 4
        roman_map["IX"] = 9
        roman_map["XL"] = 40
        roman_map["XC"] = 90
        roman_map["CD"] = 400
        roman_map["CM"] = 900
        result = 0
        rev_str = s[::-1]
        # get the index of the rule , correct the roman_map in if condition to check if the pattern exists
        subtraction_patterns = ["IV", "IX", "XL", "XC", "CD", "CM"]
        
        # Track which positions to skip (the first character of each subtraction pair)
        skip_positions = set()
        for i in range(len(s) - 1):
            two_char = s[i:i+2]
            if two_char in subtraction_patterns:
                skip_positions.add(i + 1)  # Skip the second character (the larger value)
        
        for index, romanchar in enumerate(rev_str, start=1):
            actual_index = len(s) - index
            
            # Skip if this position is the second character of a subtraction pair
            if actual_index in skip_positions:
                continue
                
            # Check if this is the first character of a subtraction pair
            if actual_index + 1 < len(s):
                two_char = s[actual_index:actual_index+2]
                if two_char in subtraction_patterns:
                    result = roman_map[two_char] + result
                    continue
                    
            # Regular character
            result = roman_map[romanchar] + result

        return result
