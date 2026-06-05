current_playlist = []

while True:
    print("\n========== HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ==========")
    print("1. Thêm bài hát mới & Phân tích dữ liệu")
    print("2. Quản lý danh sách phát")
    print("3. Tìm kiếm và thay thế tên bài hát")
    print("4. Sắp xếp danh sách phát")
    print("5. Thoát chương trình")
    print("=======================================================")
    
    main_choice = input("Chọn chức năng (1-5): ").strip()
    
    if not main_choice.isdigit():
        print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")
        continue
        
    main_choice = int(main_choice)
    
    if main_choice == 1:
        print("\n--- THÊM BÀI HÁT MỚI ---")
        song_title = input("Nhập tên bài hát: ").strip()
        artist_name = input("Nhập tên nghệ sĩ: ").strip()
        genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ").strip()
        
        if song_title == "" or artist_name == "":
            print("Tên bài hát và Nghệ sĩ không được để trống.")
            continue
            
        clean_title = song_title.title()
        clean_artist = artist_name.upper()
        
        raw_genres = genres_string.split(",")
        genre_list = []
        for g in raw_genres:
            if g.strip() != "":
                genre_list.append(g.strip())
                
        print("\nThông tin bài hát sau khi chuẩn hóa:")
        print(f"Tên bài hát: {clean_title}")
        print(f"Nghệ sĩ: {clean_artist}")
        print(f"Danh sách thể loại: {genre_list}")
        print(f"Số lượng thể loại: {len(genre_list)}")
        
        formatted_song = f"{clean_title} - {clean_artist}"
        current_playlist.append(formatted_song)
        print(f"\nĐã thêm bài hát vào Playlist: {formatted_song}")
        
    elif main_choice == 2:
        while True:
            print("\n========== QUẢN LÝ DANH SÁCH PHÁT ==========")
            print("1. Chèn bài hát vào vị trí bất kỳ")
            print("2. Xóa bài hát theo tên chính xác")
            print("3. Xóa bài hát cuối cùng")
            print("4. Xem Playlist")
            print("5. Quay lại menu chính")
            print("============================================")
            
            sub_choice = input("Chọn chức năng con (1-5): ").strip()
            if not sub_choice.isdigit():
                print("Lựa chọn phải là số nguyên, vui lòng nhập lại.")
                continue
                
            sub_choice = int(sub_choice)
            
            if sub_choice == 1:
                print("\n--- CHÈN BÀI HÁT VÀO PLAYLIST ---")
                idx_input = input("Nhập vị trí index muốn chèn: ").strip()
                
                is_valid_idx = True
                if not idx_input.lstrip('-').isdigit():
                    is_valid_idx = False
                else:
                    insert_index = int(idx_input)
                    if insert_index < 0 or insert_index > len(current_playlist):
                        is_valid_idx = False
                        
                song_title = input("Nhập tên bài hát: ").strip()
                artist_name = input("Nhập tên nghệ sĩ: ").strip()
                genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ").strip()
                
                if song_title == "" or artist_name == "":
                    print("Tên bài hát và Nghệ sĩ không được để trống.")
                    continue
                    
                clean_title = song_title.title()
                clean_artist = artist_name.upper()
                
                raw_genres = genres_string.split(",")
                genre_list = []
                for g in raw_genres:
                    if g.strip() != "":
                        genre_list.append(g.strip())
                        
                print("\nThông tin bài hát sau khi chuẩn hóa:")
                print(f"Tên bài hát: {clean_title}")
                print(f"Nghệ sĩ: {clean_artist}")
                print(f"Danh sách thể loại: {genre_list}")
                print(f"Số lượng thể loại: {len(genre_list)}")
                
                formatted_song = f"{clean_title} - {clean_artist}"
                
                if is_valid_idx:
                    current_playlist.insert(insert_index, formatted_song)
                    print(f"\nĐã chèn bài hát vào vị trí index {insert_index}: {formatted_song}")
                else:
                    print("\nVị trí chèn không hợp lệ.")
                    print("Bài hát sẽ được thêm vào cuối Playlist.")
                    current_playlist.append(formatted_song)
                    print(f"\nĐã thêm bài hát vào cuối Playlist: {formatted_song}")
                    
            elif sub_choice == 2:
                print("\n--- XÓA BÀI HÁT THEO TÊN ---")
                remove_name = input("Nhập chính xác tên bài hát cần xóa: ").strip()
                if remove_name in current_playlist:
                    current_playlist.remove(remove_name)
                    print(f"\nĐã xóa bài hát khỏi Playlist: {remove_name}")
                else:
                    print("\nBài hát không tồn tại trong Playlist.")
                    
            elif sub_choice == 3:
                print("\n--- XÓA BÀI HÁT CUỐI CÙNG ---")
                if len(current_playlist) == 0:
                    print("\nPlaylist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
                else:
                    removed_song = current_playlist.pop()
                    print(f"Đã xóa bài hát cuối cùng: {removed_song}")
                    
            elif sub_choice == 4:
                print("\n--- PLAYLIST HIỆN TẠI ---")
                if len(current_playlist) == 0:
                    print("[Playlist trống]")
                else:
                    for i in range(len(current_playlist)):
                        print(f"{i + 1}. {current_playlist[i]}")
                print("-------------------------")
                print(f"Tổng số bài hát hiện có: {len(current_playlist)}")
                
            elif sub_choice == 5:
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5.")
                
    elif main_choice == 3:
        print("\n--- TÌM KIẾM VÀ THAY THẾ TÊN BÀI HÁT ---")
        if len(current_playlist) == 0:
            print("\nPlaylist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
            continue
            
        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")
        
        found_any = False
        changed_count = 0
        display_index = 1
        
        for i in range(len(current_playlist)):
            if search_keyword.lower() in current_playlist[i].lower():
                found_any = True
                
        if not found_any:
            print("\nKhông tìm thấy bài hát nào chứa từ khóa này.")
        else:
            print("\nCác bài hát đã được thay đổi:")
            for i in range(len(current_playlist)):
                if search_keyword.lower() in current_playlist[i].lower():
                    old_song = current_playlist[i]
                    
                    start = 0
                    new_song = ""
                    lower_song = old_song.lower()
                    lower_search = search_keyword.lower()
                    search_len = len(search_keyword)
                    
                    while True:
                        pos = lower_song.find(lower_search, start)
                        if pos == -1:
                            new_song += old_song[start:]
                            break
                        new_song += old_song[start:pos] + replace_keyword
                        changed_count += 1
                        start = pos + search_len
                        
                    current_playlist[i] = new_song
                    print(f"{display_index}. {old_song}  ->  {new_song}")
                    display_index += 1
                    
            print(f"\nTổng số lần thay thế thành công: {changed_count}")
            
    elif main_choice == 4:
        print("\n--- SẮP XẾP DANH SÁCH PHÁT ---")
        if len(current_playlist) == 0:
            print("\nPlaylist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
            continue
            
        print("1. Sắp xếp A-Z")
        print("2. Đảo ngược danh sách")
        sort_choice = input("Chọn kiểu sắp xếp: ").strip()
        
        if sort_choice == "1":
            current_playlist.sort()
            print("\nĐã sắp xếp Playlist theo thứ tự A-Z.\n")
            print("--- PLAYLIST SAU KHI SẮP XẾP ---")
            for i in range(len(current_playlist)):
                print(f"{i + 1}. {current_playlist[i]}")
        elif sort_choice == "2":
            current_playlist.reverse()
            print("\nĐã đảo ngược thứ tự Playlist.\n")
            print("--- PLAYLIST SAU KHI ĐẢO NGƯỢC ---")
            for i in range(len(current_playlist)):
                print(f"{i + 1}. {current_playlist[i]}")
        else:
            print("Lựa chọn không hợp lệ.")
            
    elif main_choice == 5:
        print("Dữ liệu Playlist đã được lưu. Đóng hệ thống Spotify Curation.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5.")