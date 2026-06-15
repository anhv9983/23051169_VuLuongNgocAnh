import os

OUTPUT_FILE = "toan_bo_codebase.txt"
# 1. Thêm các đuôi file quan trọng trong dự án của bạn
ALLOWED_EXTENSIONS = ['.py', '.md', '.yml', '.yaml', '.txt'] 
# 2. Thêm luôn file Dockerfile (vì nó không có đuôi)
EXACT_FILES = ['Dockerfile']
# 3. Bỏ qua các thư mục dữ liệu và bộ nhớ đệm để AI không bị quá tải
EXCLUDE_DIRS = ['.git', '__pycache__', '.pytest_cache', 'data', 'outputs', 'venv', '.venv']

with open(OUTPUT_FILE, 'w', encoding='utf-8') as outfile:
    for root, dirs, files in os.walk('.'):
        # Bỏ qua các thư mục trong danh sách cấm
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        
        for file in files:
            # Kiểm tra xem file có đúng định dạng hoặc đúng tên cần gom không
            if any(file.endswith(ext) for ext in ALLOWED_EXTENSIONS) or file in EXACT_FILES:
                if file == "GomCode.py" or file == OUTPUT_FILE:
                    continue
                    
                file_path = os.path.join(root, file)
                
                outfile.write(f"\n\n{'='*50}\n")
                outfile.write(f"ĐƯỜNG DẪN FILE: {file_path}\n")
                outfile.write(f"{'='*50}\n\n")
                
                try:
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        outfile.write(infile.read())
                except Exception as e:
                    outfile.write(f"[Lỗi không thể đọc file này: {e}]\n")

print(f"Đã gom xong! Bạn hãy mở file '{OUTPUT_FILE}' lên kiểm tra nhé.")