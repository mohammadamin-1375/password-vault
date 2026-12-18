from errors import DuplicateSiteError
Entry =tuple[str,str]
class Vault:
    """رمزهای عبور سایت هارا مدیریت و نگهداری میکند"""
    def __init__(self, entries:dict[str,Entry]|None=None)->None:
        """ مخزن اولیه رمزهای عبور را ایجاد میکند"""
        if entries is None:
          entries={}
        self.entries=entries
