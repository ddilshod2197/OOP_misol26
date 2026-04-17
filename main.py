class Xodim:
    def __init__(self, ism, lavozim):
        self.ism = ism
        self.__lavozim = lavozim  # xususiy (private)
    
    def lavozim_kor(self):
        return self.__lavozim
    
    def lavozim_ozgartir(self, yangi_lavozim):
        self.__lavozim = yangi_lavozim
        print(f"✅ Lavozim yangilandi: {yangi_lavozim}")

# Test
x = Xodim("Olimjon", "Dasturchi")
print("Lavozim:", x.lavozim_kor())
x.lavozim_ozgartir("Senior Dasturchi")
print("Yangi lavozim:", x.lavozim_kor())
