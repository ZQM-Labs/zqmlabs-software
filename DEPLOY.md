# Deploy — software.zqmlabs.com

Cloudflare Pages project `software` is a **direct-upload** project (not
git-connected): nothing deploys automatically on push. The source of truth is
this repository (`ZQM-Labs/zqmlabs-software`); `site/index.html` is the whole site.

## Build (reproducible, no dependencies)

```bash
python3 build.py            # writes dist/, prints a sha256 manifest
```

`build.py` is Python-3 stdlib only and copies `site/` byte-exactly, so the
manifest identifies exactly which commit's content a bundle contains. CI
(`.github/workflows/build-verify.yml`) runs the same build on every PR and
push to `main` and fails if `dist/` differs from `site/`.

## Deploy (manual, authorized only)

Deploying changes the live site. Do not deploy without explicit owner
authorization. From a clean checkout of the commit to publish:

```bash
python3 build.py
npx wrangler@4.177.0 pages deploy dist \
  --project-name=software \
  --branch=main \
  --commit-hash="$(git rev-parse HEAD)" \
  --commit-message="$(git log -1 --pretty=%s)"
```

`--commit-hash` is required practice for this project: it records the exact
repository commit in the Cloudflare deployment metadata, which is how the
live content's provenance is proven later. Never deploy from a dirty tree;
the recorded hash must describe the uploaded bytes.

Alternative uploader: `python3 deploy.py dist main` (direct-upload API
helper). It only runs inside the Muse environment (it imports the
`custom.cloudflare` surrogate credential helper) and needs the pinned
dependency in `requirements.txt` (`pip install -r requirements.txt`). It
records the same commit hash/message metadata. Prefer wrangler anywhere else.

## Verify after deploy

```bash
curl -s https://software.zqmlabs.com/ | sha256sum   # compare with the build manifest
```

Note: Cloudflare may rewrite the served HTML (email-address obfuscation
injects `/cdn-cgi/` links), so the live hash can differ from the bundle hash
even for a correct deploy; diff the bodies and confirm the only differences
are Cloudflare's rewrites.

## Rollback

Redeploy the previous known-good commit with the same procedure
(`git checkout <sha>`, build, deploy with that `--commit-hash`), or roll back
to the earlier deployment in the Cloudflare dashboard (Pages → `software` →
Deployments). Record which commit is live after any rollback.
