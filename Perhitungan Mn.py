#Reski Chandra Kumala_3035251008#

from random import *
from math import *
import math

nama_file=input("name of output file ? ")
output_File=open(nama_file,'w') # create file untuk luaran

nsimulasi=500

n=int(nsimulasi) #define as integer

#Tinggi Balok (h)
#Distribusi Normal
rata2_h=996.8
stadev_h=6.64

#Mutu Baja (fy)
#Distribusi Gumbel
rata2_fy = 400
stadev_fy = 20
Varian_fy = stadev_fy ** 2.0
Sigma_fy = sqrt(6 * Varian_fy / (3.14 ** 2.))
mu_fy = rata2_fy - 0.5772 * Sigma_fy
Scale_fy = Sigma_fy
Loc_fy = mu_fy

#Luas tulangan (Ast)
#Distribusi Lognormal
rata2_Ast = 6000
stadev_Ast = 500
Varian_Ast = stadev_Ast/rata2_Ast
Sigma_Ast2 = math.log(Varian_Ast ** 2 + 1)
Sigma_Ast = sqrt(Sigma_Ast2)
mu_Ast = (math.log(rata2_Ast))-(0.5 * Sigma_Ast2)

#Generate Mn 500 random simulasi
Mn_list = []
for i in range(nsimulasi):

    h = rata2_h + (stadev_h*sqrt(-2. * log(random())) * (cos(2. * 22. / 7. * random())))

    # Fy = mu-Sigma*math.log(-math.log(random()))
    Fy = mu_fy - Sigma_fy * log(-log(random()))

    # Ast = exp (Y)
    Y = mu_Ast + (Sigma_Ast * (sqrt(-2. * log(random())) * (cos(2. * 22. / 7. * random()))))
    Ast = math.exp(Y)

    Mn = Ast * Fy * h #Nmm
    Mn2 = Mn/(10**7) #Ton-m

    Mn_list.append(Mn2)

    print(f"Simulasi {i+1}: Mn = {Mn2}")

    Mn3=str(Mn2)
    output_File.write(Mn3)
    output_File.write('\n') #turun 1 line

#Histogram Lognormal
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.hist(Mn_list, bins=25, edgecolor='black')
plt.title("Histogram Mn")
plt.xlabel("Mn (Ton-m)")
plt.ylabel("Frekuensi")
plt.grid(True, linestyle="--", alpha=0.4)

plt.show()