# Sample corpus

Committed files here are **local sources** for [`01_ingestion_sources`](../../../docs/rag_architecture/01_ingestion_sources.ipynb). Loaders can copy them into `data/.cache/` using [`../manifests/local_ingestion_demo.json`](../manifests/local_ingestion_demo.json).

| Folder | Contents |
|:---|:---|
| `pdfs/` | **pdfjs_helloworld.pdf** — Mozilla pdf.js sample. |
| `web/` | **sample_article.html** — simple HTML article. |
| `notes/` | Short `.txt` notes. |

**Large / “real” PDFs:** not committed. The ingestion notebook can download an example paper on the fly from arXiv; see [`../manifests/flight_download_demo.json`](../manifests/flight_download_demo.json).

**Licenses:** W3C and pdf.js samples follow their project terms. For arXiv downloads, follow the license on the arXiv abstract page.
