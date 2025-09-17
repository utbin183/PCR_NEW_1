import os

# Lấy đường dẫn thư mục hiện tại của file (PCR/)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# -----------------
# DATASET ROOTS
# -----------------
cifar_10_root   = os.path.join(BASE_DIR, 'cifar-10-batches-py')
cifar_100_root  = os.path.join(BASE_DIR, 'cifar-100-python')
cub_root        = os.path.join(BASE_DIR, 'CUB_200_2011')
aircraft_root   = os.path.join(BASE_DIR, 'fgvc-aircraft-2013b')
car_root        = os.path.join(BASE_DIR, 'cars_train', 'cars_train')

# OSR Split dir
osr_split_dir   = os.path.join(BASE_DIR, 'data', 'ssb_splits')

# -----------------
# OTHER PATHS
# -----------------
exp_root        = os.path.join(BASE_DIR, 'exps_results')  
