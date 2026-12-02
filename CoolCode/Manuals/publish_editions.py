"""Publish immutable product editions. GitHub holds repository access; CoolCode runs MMA and MDX."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
LANGUAGES = ("es", "en", "ca", "fr", "de", "it", "pt")
EXPECTED = {f"Manual-{lang}.{ext}" for lang in LANGUAGES for ext in ("md", "pdf")}

def git(*args):
    return subprocess.check_output(["git", "-c", f"safe.directory={ROOT.as_posix()}", "-C", str(ROOT), *args]).decode().strip()

def fingerprint(product, sha):
    base = product.relative_to(ROOT).as_posix()
    rows = git("ls-tree", "-r", sha, "--", base).splitlines()
    items = []
    for row in rows:
        meta, name = row.split("\t", 1)
        p = name[len(base)+1:]
        if p == "docs/Manual-es.md" or (p.startswith(("screenshots/","docs/","media/")) and not p.startswith(("docs/versions/","docs/archive/")) and p.lower().endswith((".png",".jpg",".jpeg",".webp",".svg",".gif"))):
            items.append(row)
    return hashlib.sha256("\n".join(items).encode()).hexdigest()

def remote_files(folder, version, commit):
    oidc_url = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"]+"&audience=https%3A%2F%2Fcoolcode.ai%2Fmanual-editions"
    target = f"https://coolcode.ai/api/manual-editions/{folder}/{version}/{commit}"
    deadline = time.monotonic()+1200
    while time.monotonic()<deadline:
        req = Request(oidc_url,headers={"Authorization":"Bearer "+os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]})
        with urlopen(req, timeout=30) as reply:
            identity = json.load(reply)["value"]
        try:
            with urlopen(Request(target, data=b"",headers={"Authorization":"Bearer "+identity}),timeout=45) as reply:
                if reply.status == 200:
                    with ZipFile(io.BytesIO(reply.read(32*1024*1024))) as archive:
                        if set(archive.namelist()) != EXPECTED or len(archive.infolist()) != len(EXPECTED):
                            raise ValueError(f"{folder}: incomplete edition")
                        return {name:archive.read(name) for name in EXPECTED}
                if reply.status!=202:
                    raise RuntimeError(f"Unexpected build status {reply.status}")
        except HTTPError as exc:
            if exc.code not in (429,502,503,504): raise
        except (URLError,TimeoutError):
            pass
        time.sleep(10)
    raise TimeoutError(f"{folder}: CoolCode did not finish the edition")

def validate(files, version, commit):
    if set(files)!=EXPECTED: raise ValueError("Incomplete edition")
    for lang in LANGUAGES:
        md=files[f"Manual-{lang}.md"].decode()
        pdf=files[f"Manual-{lang}.pdf"]
        if not (f"language: {lang}\n" in md[:300] and f"manual_version: {version}\n" in md[:300] and commit in md[:300] and "\n# " in md): raise ValueError(f"Invalid Markdown ({lang})")
        if not (pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-100:] and len(pdf)>1500): raise ValueError(f"Invalid PDF ({lang})")

def run(cache, probe):
    commit = git("rev-parse","HEAD")
    for source in sorted((ROOT/"CoolCode/Release").glob("*/docs/Manual-es.md")):
        docs, product = source.parent, source.parent.parent
        if probe and product.name!=probe: continue
        key = fingerprint(product,commit)
        manifest = docs/"current.json"
        current = json.loads(manifest.read_text()) if manifest.exists() else {"version":"1.1"}
        if current.get("fingerprint")==key and not probe: continue
        major,minor=map(int,current["version"].split("."))
        version=f"{major}.{minor+1}"
        if cache:
            path=cache/product.name/commit/version
            files={name:(path/name).read_bytes() for name in EXPECTED}
        else:
            files=remote_files(product.name,version,commit)
        files={name:(data.replace(b"\r\n",b"\n") if name.endswith(".md") else data) for name,data in files.items()}
        validate(files,version,commit)
        if probe:
            print(f"{product.name}: validated the seven editions in CoolCode")
            return
        dest=docs/"versions"/version
        dest.mkdir(parents=True,exist_ok=False)
        for name,data in files.items(): (dest/name).write_bytes(data)
        entry=dict(version=version,sourceCommit=commit,languages=LANGUAGES,fingerprint=key,
                   sha256={k:hashlib.sha256(v).hexdigest() for k,v in sorted(files.items())})
        (dest/"edition.json").write_text(json.dumps(entry,indent=2)+"\n")
        manifest.write_text(json.dumps(entry,indent=2)+"\n")
        (docs/"Manual-es.pdf").write_bytes(files["Manual-es.pdf"])
        print(f"{product.name}: v{version}, seven Markdown files and PDFs")
    if probe: raise ValueError("Unknown product")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--cache",type=Path)
    parser.add_argument("--probe",default="")
    args=parser.parse_args()
    run(args.cache,args.probe)
