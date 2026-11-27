import hashlib,json,urllib.request
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent
url='https://raw.githubusercontent.com/scikit-learn/scikit-learn/1.1.3/sklearn/datasets/data/boston_house_prices.csv'
def main():
 root=ROOT/'runtime';root.mkdir(exist_ok=True)
 if (root/'boston.csv').exists():print('Using cached historical dataset');return
 raw=urllib.request.urlopen(url,timeout=30).read();(root/'boston.csv').write_bytes(raw);(root/'source.json').write_text(json.dumps(dict(url=url,sha256=hashlib.sha256(raw).hexdigest(),retrieved_utc=datetime.now(timezone.utc).isoformat()),indent=2))
if __name__=='__main__':main()
