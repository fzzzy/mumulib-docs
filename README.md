mumulib
=====

Two libraries, released together as one version:

- [The TypeScript library](typescript.md), on npm: components, each one
  `.sfc.html` file of an HTML template and the class that fills it, and the
  app, a page whose own HTML is its template and whose class keeps the state.
  Its guide begins with four small examples -- a component, an app, binding
  and a dialog -- and each part, importable alone, has its own page in
  [`docs/`](docs/): `mumu`, `app`, `state`, `patslot`, `dialog`,
  `events`, `sync`, and the Vite plugins.
- [The Python package](python.md), on PyPI: an ASGI server that
  publishes a Python object at URLs, with shape checking and server-side HTML
  templates in the same `data-slot` markup `patslot` fills.

[CHANGELOG.md](CHANGELOG.md) says what changed in each release.

[development.md](development.md) is how to work on mumulib itself, in its
own repository, [mumulib](https://github.com/fzzzy/mumulib).
