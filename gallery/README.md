# Interactive traditional-colour and motif archive

A static browser interface over the repository's DTCG tokens, palette cards,
tradition guides and SVG motif assets. It does not duplicate or rewrite the
underlying research data.

## Preview locally

From the repository root:

```bash
python3 -m http.server 8000
```

Open <http://localhost:8000/gallery/>.

## GitHub Pages

The `.github/workflows/deploy-pages.yml` workflow assembles a clean static
site from this folder and the required palette, guide, token and pattern
assets. After this change is merged into `main`, set **Settings → Pages →
Build and deployment → Source → GitHub Actions** once. Subsequent pushes to
`main` deploy the gallery automatically.

The gallery can also be served directly from the repository at
`/gallery/`; its asset paths adapt to either route.
