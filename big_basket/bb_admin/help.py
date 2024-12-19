FILE_EXTENSIONS={'txt','pdf','png','jpg','jpeg'}

def allowed_extensions(file_name):
    return '.' in file_name and file_name.rsplit('.',1)[1].lower() in FILE_EXTENSIONS

def get_extensions(file_name):
    return file_name.rsplit('.',1)[1].lower()