# Interactive traditional-colour and motif archive

A static research archive over the repository's DTCG tokens, palette cards,
tradition guides and SVG motif assets. The directory links to a dedicated
study page for each tradition. Study pages expose material and surface notes, separate HEX and origin
confidence, linked museum/heritage sources with their limitations, motif
downloads, application studies, contrast checking, copyable palette CSS and
the full research guide. The source registry at `research/sources.json` is
loaded at runtime and included in the GitHub Pages artifact. The interface
does not duplicate or rewrite the underlying research data.

## Preview locally

From the repository root:

```bash
python3 -m http.server 8000
```

Open <http://localhost:8000/gallery/>. For example, open
<http://localhost:8000/gallery/tradition.html?group=dong-ho> for a tradition
study and its application previews.

## GitHub Pages

The `.github/workflows/deploy-pages.yml` workflow assembles a clean static
site from this folder and the required palette, guide, token and pattern
assets. After this change is merged into `main`, set **Settings → Pages →
Build and deployment → Source → GitHub Actions** once. Subsequent pushes to
`main` deploy the gallery automatically.

The gallery can also be served directly from the repository at
`/gallery/`; its asset paths adapt to either route.
