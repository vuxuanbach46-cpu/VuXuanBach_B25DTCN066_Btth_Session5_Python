#  input : số lượng nhân viên 
#        : Thông tin của từng nhân viên : tên , số ngày làm vc 
# check điều kiện nhập 

# Nhập số lượng nhân viên 
while True :
  number_employess = input('Nhập số lượng nhân viên: ')
  
  if number_employess.strip() == "" :
    print("Không đc để trống !!") 
    continue
  
  try :
    number_employess = int(number_employess)
  except ValueError :
    print('Phải nhập số nguyên')
    continue
    
  if number_employess <= 0 :
    print("Số lượng nhân viên phải > 0")
    continue
    
  break

for i in range(1 , number_employess + 1) :
  
  # Nhập thông tin từng nhân viên 
  full_name = input(f'Nhập tên nhân viên {i}: ')
  
  while True :
    number_working_day = input(f'Nhập số ngày làm việc của nhân viên {i}: ')
    
    if number_working_day.strip() == "" :
      print("Không đc để trống !!") 
      continue
    
    try :
      number_working_day = int(number_working_day)
    except ValueError :
      print('Phải nhập số nguyên')
      continue
      
    break
  
  if number_working_day < 0 or number_working_day > 22 :
    print('Dữ liệu không hợp lệ !!')
    continue
  
  # Nhân viên nghỉ toàn bộ 
  if number_working_day == 0 :
    print('Nhân viên nghỉ toàn bộ')
  else : 
    # Hiển thị số ngày làm việc 
    # for1 chạy số ngày làm việc
    
    print(f'{full_name} :' , end= "")
    for ii in range(0 , number_working_day) :
      # for2 in ký tự *
      for jj in range (1) :
        print ("*" , end = "") 
    print()
    
  #Thống kê mức độ  làm việc 
  if number_working_day > 18 :
    print('Làm việc chăm chỉ')
  elif number_working_day < 10 :
    print("Làm việc ít")
  else :
    print("Làm việc bình thường")
      
  
  