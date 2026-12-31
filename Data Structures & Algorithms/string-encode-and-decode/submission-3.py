class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_word_list = []
        for word in strs:
            n = len(word)
            encoded_word = str(n)+'#'+(word)
            encoded_word_list.append(encoded_word)
        encoded_string = ''.join(encoded_word_list)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        string_length = 0
        decoded_word = ''
        final_list = []
        end_of_previous_word = 0
        for char in range(0,len(s)):
            if s[char] == '#':
                try:
                    string_length = int(s[end_of_previous_word:char])
                    decoded_word = s[char+1:char+ 1 +string_length]
                    end_of_previous_word = char+ 1 + string_length
                    final_list.append(decoded_word)
                except:
                    pass
        return final_list