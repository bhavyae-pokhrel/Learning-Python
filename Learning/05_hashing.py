from log import get_log
import hashlib
import os

def get_hash(file_name): #! from file name get md5 hash
    try:
        script_path = os.path.abspath( __file__)
        current_file_name = os.path.basename(script_path)
        logger = get_log(current_file_name)

        hash_obj = hashlib.md5()
        hash_obj.update(file_name.encode('utf-8'))
        logger.info(f'{file_name},{hash_obj.hexdigest()},{os.path.abspath(file_name)}')
        return hash_obj.hexdigest()


    except Exception as e:
        logger.error('Error during hashing',exc_info=True)





def get_hash_filename(file_name): #! from file name get md5 hash
    try:
        script_path = os.path.abspath( __file__)
        current_file_name = os.path.basename(script_path)
        logger = get_log(current_file_name)

        hash_obj = hashlib.md5()

        with open(file_name, 'rb') as f:
           for chunk in iter(lambda: f.read(4096), b""):
               hash_obj.update(chunk)

        logger.info(f'{file_name},{hash_obj.hexdigest()},{os.path.abspath(file_name)}')
        return hash_obj.hexdigest()

    except Exception as e:
        logger.error('Error during hashing',exc_info=True)