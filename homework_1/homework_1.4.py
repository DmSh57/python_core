#В строке "Ivanou Ivan" поменяйте местами слова: "Ivanou Ivan" => "Ivan Ivanou"
fullname = "Ivanou Ivan"
dropname = fullname.split()
dropname[0], dropname[1] = dropname[1], dropname[0]
result = " ".join(dropname)
print(result)