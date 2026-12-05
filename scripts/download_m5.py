"""Download the three original M5 files from a fixed public Zenodo record."""
import hashlib
from pathlib import Path
import urllib.request
ROOT=Path(__file__).resolve().parents[1]
FILES={'calendar.csv':'3ffeab2991b0c8e861d008b39ea4c95c',
       'sales_train_validation.csv':'26a366a25beb57b0a8f4c7b148758f94',
       'sell_prices.csv':'08c591caa99e55daf3e0ccac913f7c85'}
if __name__=='__main__':
    (ROOT/'data').mkdir(exist_ok=True)
    for name,digest in FILES.items():
        target=ROOT/'data'/name
        if target.exists() and hashlib.md5(target.read_bytes()).hexdigest()==digest:
            print('Verified',name);continue
        temp=target.with_suffix('.download')
        print('Downloading',name,flush=True)
        urllib.request.urlretrieve(f'https://zenodo.org/records/10203108/files/{name}?download=1',temp)
        if hashlib.md5(temp.read_bytes()).hexdigest()!=digest:
            raise ValueError('Checksum mismatch: '+name)
        temp.replace(target)
        print('Verified',name)
