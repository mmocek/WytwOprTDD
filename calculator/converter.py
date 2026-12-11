class BaseConverter:
    def tohex(self, val, nbits) -> str:
        return hex((val + (1 << nbits)) % (1 << nbits))
    
    def convert_dec_to_hex(self, dec, type) -> str: 
        return self.tohex(dec, 8)