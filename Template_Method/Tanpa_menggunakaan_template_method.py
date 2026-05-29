class RumahA:
    def bangun(self):
        print("[Rumah A] Menyiapkan pondasi beton...")
        print("[Rumah A] Memasang pintu kayu...")   
        print("[Rumah A] Memasang jendela kaca biasa...")  
        print("[Rumah A] Memasang atap genteng...")  
        print("[Rumah A] Rumah selesai dibangun!\n")


class RumahB:
    def bangun(self):
        print("[Rumah B] Menyiapkan pondasi beton...")  
        print("[Rumah B] Memasang pintu kayu mahoni...")  
        print("[Rumah B] Memasang jendela kaca tempered...")  
        print("[Rumah B] Memasang atap sirap mewah...")  
        print("[Rumah B] Rumah selesai dibangun!\n")  


class RumahC:
    def bangun(self):
        print("[Rumah C] Menyiapkan pondasi beton...")  
        print("[Rumah C] Memasang pintu garasi otomatis...")
        print("[Rumah C] Memasang jendela kaca kecil...")
        print("[Rumah C] Memasang atap baja ringan...")
        print("[Rumah C] Rumah selesai dibangun!\n")  


# Client code — harus pakai if/else untuk pilih kelas
tipe = "C"
if tipe == "A":
    RumahA().bangun()
elif tipe == "B":
    RumahB().bangun()
elif tipe == "C":
    RumahC().bangun()