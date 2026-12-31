from errors import DuplicateSiteError , SiteNotFoundError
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
    def find(self, text: str) -> dict[str, Entry]:
        """سایت‌ها را بر اساس متن جستجو پیدا می‌کند"""
        text = text.lower()
        result = {}
        for site, entry in self.entries.items():
            if text in site:
                result[site] = entry
        return result
    def list_sorted(self) -> list[tuple[str, str, str]]:
        """اطلاعات سایت ها را بر اساس نام سایت به ترتیب حروف الفبا مرتب کرده و برمیگداند"""
        result=[]
        for site in sorted(self.entries):
           username,password=self.entries[site]
           result.append((site,username,password))
        return result
 
    def get(self,site:str)->Entry:
        """اطلاعات ورود یک سایت را برمیگرداند,اگر سایتی نباشه خطا میدهد"""
        site=site.strip().lower()
        if site not in self.entries:
          raise SiteNotFoundError(site)
        return self.entries[site]

    def edit_entry(self,site:str , username:str , password:str)->None:
      """اطلاعات یک سایت رو ویرایش میدهد"""
      site=site.strip().lower()
      self.get(site)
      self.entries[site]=(username,password)
    
    def delete_entry(self,site:str)->None:
      """اطلاعات یک سایت را از گاوصندوق حذف میکند"""
      site=site.strip().lower()
      self.get(site)
      del self.entries[site]
    def find_reused_passwords(self)->dict[str,list[str]]:
       """رمزهای تکراری و سایت هایی که از انها استفاده میکنند را برمیگرداند"""
       passwords={}
       for site,account in self.entries.items():
          username, password=account
          if password not in passwords:
           passwords[password]=[]
          passwords[password].append(site)
       result={}
       for password,sites in passwords.items():
         if len(sites)>1:
           result[password]=sorted(sites)
       return result
    def __len__(self)->int: 
       """تعداد سایت های ذخیره شده را برمیگرداند """
       return len(self.entries)

from config import WEAK 
from console_ui import ask_yes_no , get_text , mask,print_table
from generator import PasswordGenerator, check_strength 
from logger import write_log
from storage import save_vault

def ask_password() -> str:
    """دریافت رمز عبور از کاربر یا ساخت رمز تصادفی"""
    use_generator =  ask_yes_no("Do you want to generate a password automatically?")
    if  use_generator:
        password =PasswordGenerator(16).generate()
    else:
        password= get_text("Enter your password:")
    if check_strength(password)==WEAK:
            print("Warning:This password is weak")
    return password

def menu_add(vault: Vault) -> None:
     """افزودن اطلاعات یک سایت جدید به گاوصندوق رمز ها""" 
     site=get_text("Enter website:")
     username=get_text("Enter username:")
     password=ask_password()
     try:
        vault.add_entry(site,username,password )
        print("Entry added successfully")
     except DuplicateSiteError:
        print("This website already exists")
        if ask_yes_no("Do you want to update the existing entry?"):
           vault.edit_entry(site,username,password)
           print("Entry updated successfully")
        else:
           print("Operation cancelled")
           return 
     save_vault(vault.entries)
     write_log(f"Vault entry saved:{site}")

def menu_search(vault:Vault)->None:
     """جست و جوی یک سایت در گاوصندوق رمزها"""
     text=get_text("Enter website or search text:")
     results=vault.find(text)
     if results:
          print("search results:")
          for site in results:
           print(site)
     else:
          print("NO matching entries found")

def menu_list(vault:Vault)->None:
     """نمایش تمام اطلاعات ذخیره شده در گاوصندوق"""
     entries=vault.list_sorted()
     if not entries:
          print("Vault is empty")
          return
     show_passwords=ask_yes_no("Do you want to show passwords?")
     entries_list=[]
     for site,username,password in entries:
          if not show_passwords:
               password=mask(password)
          entries_list.append((site,username,password))
     print_table(["Site","Username","Password"], entries_list)

def menu_edit(vault:Vault)->None:
     """ویرایش اطلاعات یک سایت ذخیره شده"""
     site=get_text("Enter website to edit:")
     vault.get(site)
     username=get_text("Enter new username:")
     password=ask_password()
     vault.edit_entry(site,username,password)
     save_vault(vault.entries)
     write_log(f"Vault entry edited:{site}")
     print("Entry updated successfully")

def menu_delete(vault:Vault)->None:
     """حذف اطلاعات یک سایت از گاوصندوق رمزها"""
     site=get_text("Enter website to delete:")
     vault.get(site)
     if not ask_yes_no("Are you sure you want to delete?"):
        print("Operation cancelled")
        return
     vault.delete_entry(site)
     save_vault(vault.entries)
     write_log(f"Vault entry delete:{site}")
     print("Entry deleted successfully")

if __name__=="__main__":
    v=Vault()
    print(v.entries)
    v.add_entry("GitHub","Ali","1234")
    print(v.entries)
    v.add_entry("Gitland","Reza","1357")
    v.add_entry("Gmail","Sara","abcd")
    print(v.find("GIT"))
    print(v.find("zzz"))
    print(v.list_sorted())
    v = Vault({
    "gmail": ("c", "other"),
    "github": ("a", "same"),
    "digikala": ("b", "same")})
    print(v.find_reused_passwords())
    print(Vault().find_reused_passwords())
