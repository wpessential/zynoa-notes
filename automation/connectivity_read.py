"""Manual CI connectivity gate. Read-only; no provider credentials in Git/logs."""
import hashlib, os, re, sys, tempfile
from pathlib import Path

def check(value):
    if not value:
        raise ValueError("verification failed")

def main():
    import kagglehub
    from huggingface_hub import HfApi, hf_hub_download
    names=("HF_READ_TOKEN","ZYNOA_HF_REPO","KAGGLE_API_TOKEN","ZYNOA_KAGGLE_PIN","ZYNOA_KAGGLE_SHA256")
    check(all(os.environ.get(n) for n in names))
    token=os.environ["HF_READ_TOKEN"]
    repo=os.environ["ZYNOA_HF_REPO"]
    pin=os.environ["ZYNOA_KAGGLE_PIN"]
    digest=os.environ["ZYNOA_KAGGLE_SHA256"]
    check(re.fullmatch(r"[^/]+/[^/]+/versions/[1-9][0-9]*",pin))
    check(re.fullmatch(r"[0-9a-f]{64}",digest))
    api=HfApi(token=token)
    info=api.dataset_info(repo,token=token,timeout=20)
    check(info.private is True and info.id==repo and info.sha)
    with tempfile.TemporaryDirectory() as temp:
        p=Path(hf_hub_download(repo_id=repo,repo_type="dataset",filename="connection-test.txt",revision=info.sha,token=token,cache_dir=temp,force_download=True,etag_timeout=20))
        check(p.stat().st_size==27)
        b=p.read_bytes()
        check(hashlib.sha1(("blob "+str(len(b))).encode()+bytes([0])+b).hexdigest()=="c03b7b52779204d45a0c8de37157c1e77830661a")
    p=Path(kagglehub.dataset_download(pin,path="ZYNOA-CPU-SNAPSHOT.txt",force_download=True))
    check(p.is_file() and p.stat().st_size<=8*1024*1024)
    check(hashlib.sha256(p.read_bytes()).hexdigest()==digest)
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(1)
