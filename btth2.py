name_shop = ''
description = ''
code_list = []
while True:
    choice = input('''
+==============================================================+
|        HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE             |
+==============================================================+
| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê             |
| 2. Chuẩn hóa tên shop                                        |
| 3. Kiểm tra mã giảm giá hợp lệ                               |
| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm         |
| 5. Thoát chương trình                                        |
+==============================================================+
> Mời bạn chọn chức năng (1-5): ''').strip()
    if choice == '1':
        while True:
            name_shop = input('Nhập tên shop: ').strip()
            if name_shop != '':
                break
            print('Tên shop không được rỗng')
        pro_name = input('Nhập tên sản phẩm: ').strip().title()
        description = input('Nhập mô tả sản phẩm: ').strip()
        if description == '':
            print('Mô tả không được rỗng')
            break
        category = input('Nhập danh mục sản phẩm: ').strip().lower()
        keyword = input('Nhập danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy (","): ')
        print('Tên shop:', name_shop)
        print('Tên sản phẩm:', pro_name)
        print('Mô tả sản phẩm:', description)
        print('Độ dài mô tả sản phẩm:', len(description))
        print('Danh mục sản phẩm:', category)
        keyword_list = keyword.split(',')
        print('Danh sách từ khóa: ', end='')
        for i in range(len(keyword_list)):
            keyword_list[i] = keyword_list[i].strip()
            print(keyword_list[i], end=' ')
        print('Số lượng từ khóa tìm kiếm:', len(keyword_list))
        print('Mô tả sản phẩm được chuyển toàn bộ sang chữ thường:', description.lower())
        print('Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa:', description.upper())
    elif choice == '2':
        if name_shop == '':
            print('Chưa có tên shop')
        else:
            print('Tên shop ban đầu:', name_shop)
            if name_shop.startswith('shop-'):
                name_shop = name_shop.lower().replace(' ', '-')
            else:
                name_shop = 'shop-' + name_shop.lower().replace(' ', '-')
            print('Tên shop sau khi được chuẩn hoá:', name_shop)
    elif choice == '3':
        discount_code = input('Nhập một mã giảm giá: ').strip()
        if discount_code == '':
            print('Mã giảm giá không được rỗng')
        elif not(discount_code.startswith('#')):
            print('Mã giảm giá không được chứa khoảng trắng')
        elif 12 >= len(discount_code) >= 6:
            print('Mã giảm giá phải có độ dài từ 6 đến 12 ký tự')
        elif not(discount_code.issupper()):
            print('Mã giảm giá phải được viết hoa toàn bộ')
        elif not(discount_code.isalnum):
            print('Mã giảm giá chỉ được chứa chữ cái và chữ số')
        elif not(discount_code.startswith('SALE')):
            print('Mã giảm giá phải bắt đầu bằng chuỗi SALE')
        else:
            print('Mã giảm giá hợp lệ')
            code_list.append(discount_code)
            print('Danh sách mã giảm giá hiện tại: ', end='')
            for i in range(len(code_list)):
                print(code_list[i], end = ' ')
    elif choice == '4':
        find_keyword = input('Nhập từ khóa cần tìm: ')
        replace_keyword = input('Nhập từ khóa thay thế: ')
        if description == '':
            print('Chưa có mô tả')
        elif description.find(find_keyword) == -1:
            print('Không tìm thấy từ khóa')
        else:
            count_find = description.count(find_keyword)
            description = description.replace(find_keyword, replace_keyword)
            print('Mô tả sau khi thay thế:', description)
            print('Số lần từ khóa cần tìm xuất hiện trong mô tả:', count_find)
    elif choice == '5':
        print('Thoát chương trình')
        break
    else:
        print('Lựa chọn không hợp lệ, yêu cầu chọn từ 1-5')