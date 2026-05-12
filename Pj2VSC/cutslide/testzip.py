import zipfile
import os
from collections import defaultdict

print("=== XEM NỘI DUNG FILE ZIP ===\n")

zip_path = input("Nhập đường dẫn file ZIP: ").strip().strip('"').strip("'")

if not os.path.exists(zip_path):
    print("❌ Không tìm thấy file!")
    exit()

try:
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        file_list = zip_ref.namelist()
        
        print(f"✅ Tổng số file trong ZIP: {len(file_list)}\n")
        
        # Phân loại theo đuôi file
        extensions = defaultdict(list)
        
        print("📋 Danh sách file trong ZIP:")
        print("-" * 80)
        
        for file in sorted(file_list):
            ext = os.path.splitext(file)[1].lower()
            extensions[ext].append(file)
            
            # Highlight file MRI
            if ext in ['.nii', '.nii.gz', '.dcm', '.ima']:
                print(f"🟢 {file}")
            else:
                print(f"   {file}")
        
        print("-" * 80)
        print("\n📊 Thống kê theo định dạng:")
        
        for ext, files in sorted(extensions.items(), key=lambda x: len(x[1]), reverse=True):
            print(f"• {ext if ext else '(không có đuôi)':<12}: {len(files):>4} file")
            
        # Đặc biệt quan tâm file MRI
        mri_count = len(extensions['.nii']) + len(extensions['.nii.gz']) + len(extensions['.dcm'])
        print(f"\n🎯 Tổng số file MRI (.nii, .nii.gz, .dcm): {mri_count} file")

except Exception as e:
    print(f"❌ Lỗi khi đọc file ZIP: {e}")