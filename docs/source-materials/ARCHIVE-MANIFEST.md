# Original source PDF archive manifest

**Status:** source archive packaged and integrity-verified locally; GitHub binary release upload is still pending.

## Archive

- File: `source-documents.zip`
- Contents: four original source PDFs listed below
- Uncompressed size: 22,911,036 bytes
- SHA-256: `f58c60b290ebd25468d677be6773fbdbb0aea4ca88239120cc3e2410844edb06`
- ZIP integrity: verified with `unzip -t`; all four entries passed.
- Local verified artifact: retained in the current working session; this path is not a GitHub-hosted download URL.

## Original PDF inventory

| Original filename | Size (bytes) | SHA-256 |
|---|---:|---|
| `Tri-State Public Power & Hydro Sovereignty Masterplan: Defeating the Incumbent Monopoly.pdf` | 356,272 | `e3068a00b802dcc62dd2d7bf8e9897d802eaf7000f534aa8dcef0619a0a19bff` |
| `Tucker Power DSO Blueprint.pdf` | 22,173,833 | `470c66eb43f7883d83fca62db422b933c1b0d4ca81257e9a654193be1e0b4731` |
| `Tucker Power Implementation Specification.pdf` | 257,742 | `c10a9e8b9dd3394ce6b15c67c472cb9ee8a9e2e98f85a0c94c9787997b4baf4e` |
| `tucker-power-sovereignty-proof.pdf` | 123,189 | `37bd58fc635abadf8838179f345d734b049416bed5f0fea4abe032391b793c97` |

## Publication procedure

1. Upload `source-documents.zip` as a binary asset to a GitHub Release for this repository, or upload the four PDFs using Git LFS.
2. Download the published asset and verify its SHA-256 against the archive digest above.
3. Replace the pending status in this manifest with the immutable GitHub release asset URL, release tag, publication date, and verified download digest.
4. Keep the extracted text and explicitly lossy OCR records in `docs/source-materials/`; they are research derivatives and do not replace the originals.

**Important:** Do not commit a Git LFS pointer without successfully uploading the corresponding LFS object. Do not represent this local ZIP or this manifest as a GitHub-hosted binary archive.
