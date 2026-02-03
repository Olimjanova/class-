# from abc import ABC, abstractmethod
# from typing import List
# class JamoaAzo(ABC):
#     def __init__(self, ism):
#         self.ism = ism
#     @abstractmethod
#     def vazifa(self):
#         """Har bir rol uchun aniq vazifalarni qaytaring"""
#         return NotImplementedError
# class BackendDasturchi(JamoaAzo):
#     def vazifa(self):
#         return "API va ma'lumotlar bazasi bilan ishlash"
#
# class Fronteddasturchi(JamoaAzo):
#     def vazifa(self):
#         return"UI va foydalanuvchi interfeysini yasaydi"
#
# class Tester(JamoaAzo):
#     def vazifa(self):
#         return "Tizimni test qiladi!"
#
# def hisobot (azolar:List[JamoaAzo]):
#     for azo in azolar:
#         print(f"Ism:{azo.ism},Vazifa:{azo.vazifa()}")
#
# jamoa=[
#     BackendDasturchi("Marjona"),
#     Fronteddasturchi("Rayxona"),
#     Tester("Maftuna"),
# ]
# hisobot(jamoa)


#5-MASALA
class Shaxs:
    def __init__(self,ism):
        self.ism = ism

class Talaba(Shaxs):
    def __init__(self,ism,id_raqam):
        super().__init__(ism)
        self.id_raqam = id_raqam

class ImtihonNatijasi(Talaba):
    def __init__(self,ism,id_raqam,baholar):
        super().__init__(ism,id_raqam)
        self.baholar = baholar

    def ortalama(self):
        ortacha=sum(self.baholar)/len(self.baholar)
        return ortacha

    def status(self):
        o=self.ortalama()
        if o >= 86:
            return "A'lo"
        elif 71 <= o <= 85:
            return"Yaxshi"
        elif 56 <= o <= 70:
            return"Qoniqarli"
        else:
            return"Qoniqarsiz"
natija=ImtihonNatijasi("Sherzodbek","IT001",[50,50,100])

print(natija.ism)
print(natija.id_raqam)
print(natija.ortalama())
print(natija.status())


