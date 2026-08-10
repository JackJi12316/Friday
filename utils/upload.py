import os

from utils import FILE_RESULT_CODE



def upload_file(source_file_name: str, target_file_path: str) -> int:
    if not os.path.exists(target_file_path + source_file_name):
        return FILE_RESULT_CODE["FILE_EXISTS"]
        

    # Implementation for uploading file
    try:
        # Simulate file upload logic here
        # For example, you might copy the file to a target directory
        os.makedirs(target_file_path, exist_ok=True)
        with open(source_file_name, 'rb') as source_file:
            with open(os.path.join(target_file_path, source_file_name), 'wb') as target_file:
                target_file.write(source_file.read())
        return FILE_RESULT_CODE["SUCCESS"]
    except Exception as e:
        print(f"Upload failed: {e}")
        return FILE_RESULT_CODE["UPLOAD_FAILED"]


def save_to_rag():
    pass


def save_to_ref():
    pass


