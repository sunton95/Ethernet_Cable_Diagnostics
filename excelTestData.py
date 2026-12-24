from openpyxl import Workbook
"""
  Code for converting the txt log file into a excel spreadsheet
"""
    
workbook = Workbook()
sheet = workbook.active

#Location of the log file 
name = "TestData/Open0-130m"
strorg = name + ".txt"
strvct = name + "vct.txt"

f = open(strorg, "r")
d = open(strvct, "r")
vct_data = []
data = []

sheet["C4"] = "Rx0"
sheet["D4"] = "Rx1"
sheet["E4"] = "Rx2"
sheet["F4"] = "Rx3"
sheet["G4"] = "Distance (m)"
sheet["H4"] = "VCT Response"

for x in f:
    y = x.replace('\n', '')
    x = y.replace('mV', '')
    y = x.replace('m', '')
    x = y.replace(' ', '')
    test = x.split(',')
    data.append(test)

for x in d:
   y = x.replace('\n', '')
   test = y.split(',')
   vct_data.append(test)


cha = 0
test = 1
row_inc = 1
line_inc = 1

for line in data:
  for x in range(len(line)):
    if cha%4 == 0:
      cha = 0

    if row_inc == 1:
       row = "B"
    elif row_inc == 2:
       row = "C"
    elif row_inc == 3:
       row = "D"
    elif row_inc == 4:
       row = "E"
    elif row_inc == 5:
       row = "F"

    if line[x] == '-':
      print("Channel {}, OK".format(cha))
      cha +=1
    elif line[x] == '#':
       pass
    else:
       if cha == 0:
          sheet[row + str(line_inc + 4)] = line[x + 1]
          sheet["G" + str(line_inc + 4)] = line[x]
       elif cha == 1:
          sheet[row + str(line_inc + 5)] = line[x + 1]
          sheet["G" + str(line_inc + 5)] = line[x]
       elif cha == 2:
          sheet[row + str(line_inc + 6)] = line[x + 1]
          sheet["G" + str(line_inc + 6)] = line[x]
       elif cha == 3:
          sheet[row + str(line_inc + 7)] = line[x + 1]
          sheet["G" + str(line_inc + 7)] = line[x]

       line[x + 1] = '#'
       cha +=1
      
  if test%5 == 0:       
       sheet["A" + str(test)] = "Channel 0"
       sheet["A" + str(test + 1)] = "Channel 1"
       sheet["A" + str(test + 2)] = "Channel 2"
       sheet["A" + str(test + 3)] = "Channel 3"
       row_inc = 0
       line_inc = test + 1


  test += 1
  row_inc += 1


pla = 5
kek = False

for line in vct_data:
   sheet['H'+ str(pla)] = line[0]
   sheet['I'+ str(pla)] = line[1]
   sheet['J'+ str(pla)] = line[2]
   sheet['K'+ str(pla)] = line[3]

   if kek:
      kek= False
      pla += 4
   else:
      pla +=1
      kek = True

   

name = name + ".xlsx"

workbook.save(filename=name)