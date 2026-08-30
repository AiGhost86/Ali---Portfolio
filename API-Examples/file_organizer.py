import os
import shutil

def organize_directory(directory_path):
    """
    سكربت يقوم بتنظيم الملفات في مجلد معين بناءً على امتدادها (صور، مستندات، الخ).
    يوفر الوقت والجهد للمستخدم النهائي.
    """
    if not os.path.exists(directory_path):
        return "Directory not found."
        
    # تحديد أنواع الملفات والمجلدات المقابلة لها
    file_types = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif'],
        'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
        'Videos': ['.mp4', '.mov', '.avi'],
        'Audio': ['.mp3', '.wav']
    }
    
    # إنشاء المجلدات إذا لم تكن موجودة
    for folder in file_types.keys():
        folder_path = os.path.join(directory_path, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            
    # نقل الملفات إلى المجلدات المناسبة
    moved_count = 0
    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        
        if os.path.isfile(file_path):
            file_extension = os.path.splitext(filename)[1].lower()
            
            for folder, extensions in file_types.items():
                if file_extension in extensions:
                    destination = os.path.join(directory_path, folder, filename)
                    shutil.move(file_path, destination)
                    moved_count += 1
                    break
                    
    return f"Successfully moved {moved_count} files."

# مثال للاستخدام
# organize_directory('/path/to/your/downloads')
