import shutil

def save_file(filename, dest='backups/'):
    shutil.move(filename, dest)

def compress_file(filename):
    import gzip
    with open(filename, 'rb') as f_in, gzip.open(filename + '.gz', 'wb') as f_out:
        f_out.writelines(f_in)
    return filename + '.gz'
