print("hello world")

a = int(input("masukkan angka pertama: "))
b = int(input("masukkan angka kedua: "))

print("1.penjumlahan")
print("2.pengurangan")
print("3.perkalian")
print("4.pembagian")

pilihan = int(input("pilih mana?: "))

if pilihan == 1:
  print("hasil penjumlahan adalah: ", a+b)
elif pilihan == 2:
  print("hasil pengurangan adalah: ", a-b)
elif pilihan == 3:
  print("hasil perkalian adalah: ", a*b)
elif pilihan == 4:
  if b == 0:
    print("tak terdefinisi")
  else:
    print("hasil pembagian adalah: ", )
else:
  print("woi")

  
