from abc import ABC, abstractmethod

# Abstract Class — kerangka algoritma ada di sini
class RumahBuilder(ABC):

    def bangun(self):  # Template Method — jangan di-override!
        self.tipe_rumah()
        self.siapkan_pondasi()   # sama untuk semua → default
        self.pasang_pintu()      # berbeda → abstract
        self.pasang_jendela()    # berbeda → abstract
        self.pasang_atap()       # berbeda → abstract
        self.selesai()           # sama untuk semua → default

    def siapkan_pondasi(self):   # Optional step (default)
        print("  Menyiapkan pondasi beton...")

    def selesai(self):           # Optional step (default)
        print("  Rumah selesai dibangun!\n")

    @abstractmethod
    def tipe_rumah(self): pass
    
    def pasang_pintu(self): pass   # Abstract step

    @abstractmethod
    def pasang_jendela(self): pass  # Abstract step

    @abstractmethod
    def pasang_atap(self): pass     # Abstract step


# Concrete subclasses — hanya isi bagian yang berbeda
class RumahA(RumahBuilder):
    def tipe_rumah(self):     print("  Membangun Rumah A...")
    def pasang_pintu(self):   print("  Memasang pintu kayu...")
    def pasang_jendela(self): print("  Memasang jendela kaca biasa...")
    def pasang_atap(self):    print("  Memasang atap genteng...")


class RumahB(RumahBuilder):
    def tipe_rumah(self):     print("  Membangun Rumah B...")
    def pasang_pintu(self):   print("  Memasang pintu kayu mahoni...")
    def pasang_jendela(self): print("  Memasang jendela kaca tempered...")
    def pasang_atap(self):    print("  Memasang atap sirap mewah...")


class RumahC(RumahBuilder):
    def tipe_rumah(self):     print("  Membangun Rumah C...")
    def pasang_pintu(self):   print("  Memasang pintu garasi otomatis...")
    def pasang_jendela(self): print("  Memasang jendela kaca kecil...")
    def pasang_atap(self):    print("  Memasang atap baja ringan...")


# Client code — bersih, tidak ada if/else!
for rumah in [RumahA(), RumahB(), RumahC()]:
    rumah.bangun()