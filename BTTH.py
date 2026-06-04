Dictionarys = {
    'id':1,'type': 'Xe máy','owner':'Nguyễn Văn A',
    'id':2,'type': 'Ô tô','owner':'Trần Văn B'}


user_choice = input("""
======================================
    QUẢN LÝ BÃI XE - SMART PARKING
======================================
1.  Thêm xem mới vào bãi
2.  Hiển thị danh sách xe trong bãi
3.  Xoá xe khỏi bãi
4. Thoát chương trình
======================================
Mời bạn chọn chức năng (1-4):
""")

if user_choice == 4:
    print("Thoát chương trình")
    break

    if user_choice == 1:
        user_id = input("Mời bạn nhập id:")
        user_car = input("Mời bạn nhập loại xe:")
        user_owner = input("Mời bạn nhập tên chủ xe:")

        for id in Dictionarys:
            "id" == "id" + 1
        if "type" == "":
            print("Thông tin không đuợc để trống.Yêu cầu bạn nhập thông tin")


        
    elif user_choice == 2:
  
        if Dictionary == "":
            print("Bãi xe hiện đang trống")
        else:
            print("ID     | Loại xe           | Chủ xe")
            print("----------------------------------------")
            print("1      | Xe máy            |Nguyễn Văn A")
            print("2      | Ô tô              | Trần Văn B")

    elif user_choice == 3:
        print("Bạn chọn chức năng 3")
        for id in range(1,len(Dictionarys,)):
            if 'id'.find() ==:
            print("Đã xoá xe ID [id] thành công!")
            else:
            print("Không tìm thấy xe để xoá")
            
    else:
        print("Lựa chọn không hợp lệ.Vui lòng nhập lại")