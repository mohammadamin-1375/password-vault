from errors import DuplicateSiteError
Entry =tuple[str,str]
class Vault:
    """رمزهای عبور سایت هارا مدیریت و نگهداری میکند"""
    def __init__(self, entries:dict[str,Entry]|None=None)->None:
        """ مخزن اولیه رمزهای عبور را ایجاد میکند"""
        if entries is None:
          entries={}
        self.entries=entries
def add_entry(self,site:str,username:str,password:str)->None:
        """رمز حدید اضافه میکند"""
        site=site.strip().lower()
        if not site or not username or not password:
            raise ValueError("Field can't be empty")
        if site in self.entries:
            raise DuplicateSiteError(site)
        self.entries[site] = (username, password)
