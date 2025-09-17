import pickle, os

osr_split_dir = 'D:/Đồ án chuyên ngành/code/PCR/data/ssb_splits'
os.makedirs(osr_split_dir, exist_ok=True)

# CUB splits
cub_splits = {
    'known_classes': list(range(100)),
    'unknown_classes': {
        'Hard': list(range(100,150)),
        'Medium': list(range(150,180)),
        'Easy': list(range(180,200))
    }
}
with open(os.path.join(osr_split_dir,'cub_osr_splits.pkl'),'wb') as f:
    pickle.dump(cub_splits,f)

# Stanford Cars splits
scars_splits = {
    'known_classes': list(range(98)),
    'unknown_classes': {
        'Hard': list(range(98,123)),
        'Medium': list(range(123,148)),
        'Easy': list(range(148,196))
    }
}
with open(os.path.join(osr_split_dir,'scars_osr_splits.pkl'),'wb') as f:
    pickle.dump(scars_splits,f)

# Aircraft splits
aircraft_splits = {
    'known_classes': list(range(50)),
    'unknown_classes': {
        'Hard': list(range(50,70)),
        'Medium': list(range(70,85)),
        'Easy': list(range(85,100))
    }
}
with open(os.path.join(osr_split_dir,'aircraft_osr_splits.pkl'),'wb') as f:
    pickle.dump(aircraft_splits,f)
