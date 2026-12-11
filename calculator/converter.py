class BaseConverter:
    def tohex(self, val, nbits) -> str:
        return hex((val + (1 << nbits)) % (1 << nbits))
    
    def convert_dec_to_hex(self, dec: int, type) -> str: 
        return self.tohex(dec, 8)

    def convert_hex_to_dec(self, hex: str, type: str) -> str:
        valid = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'a', 'b', 'c', 'd', 'e', 'f']
        for i, h in enumerate(hex):
            if i==0 and h != '0':   
                return 'blad'
            if i==1 and h != 'x':
                return 'blad'
            if h not in valid:
                return 'blad'    
        return int(hex, 16)