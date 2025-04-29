from fxpmath import Fxp
import warnings
class FixedPointNumber:
    def __init__(self, x, n_word = 8, n_frac = 2, signed=True, strict_representation= True):
      self.rp_dict = {
          'n_word': n_word,
          'n_frac': n_frac,
          'signed': signed
      }
      self.strict_representation = strict_representation
      
      self.fixed_point = Fxp(x, n_word= n_word, signed=signed,
                               n_frac=n_frac, overflow = 'saturate',
                               rounding = 'around')
    
 
    def __add__(self, other):
        if self.rp_dict == other.rp_dict:
          result = self.fixed_point + other.fixed_point
          return FixedPointNumber(result, **self.rp_dict)
        else:
          return None
 
 
    def __mul__(self, other):
      if self.strict_representation:
        if self.rp_dict == other.rp_dict:
          result = self.fixed_point * other.fixed_point
          return FixedPointNumber(result, **self.rp_dict)
        else:
          return "Error: Different representations"
      else:
        n_word_res = self.rp_dict['n_word'] + other.rp_dict['n_word']
        n_frac_res = self.rp_dict['n_frac'] + other.rp_dict['n_frac']
        signed_res = self.rp_dict['signed'] or other.rp_dict['signed']
        result = self.fixed_point * other.fixed_point
        return FixedPointNumber(result, n_word=n_word_res, n_frac=n_frac_res, signed=signed_res, strict_representation=False)
    
    def resize(self, n_word, n_frac, signed=True):
        resized_fp = self.fixed_point
        resized_fp.resize(n_word=n_word, n_frac=n_frac, signed=signed)
        return FixedPointNumber(resized_fp, n_word=n_word, n_frac=n_frac, signed=signed, strict_representation=self.strict_representation)
 
    def __str__(self):
        return f"{self.fixed_point}"
 
    def check_overflow(self):
        return self.fixed_point.get_status()
 
    def to_binary(self):
        return self.fixed_point.bin()
 
    def to_float(self):
        return self.fixed_point()
    def to_integer(self):
        return self.fixed_point.int()
 
    def __ge__(self, other):
        if(self.fixed_point >= other.fixed_point):
            comparison =  True
        else:
            comparison = False
        if self.strict_representation:
            if self.rp_dict == other.rp_dict:
                return comparison
            else:
                return "Error: Different representations"
        else:
           return comparison
 
 
    def __le__(self, other):
        if(self.fixed_point <= other.fixed_point):
            comparison = True
        else:
            comparison = False
        if self.strict_representation:
            if self.rp_dict == other.rp_dict:
                return comparison
            else:
                return "Error: Different representations"
        else:
            return comparison