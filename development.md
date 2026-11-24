Development
=====

It needs [uv](https://docs.astral.sh/uv/) for the Python and Node for the
TypeScript; everything runs from the mumulib repository's root, through its Makefile.

- `make check` runs everything CI runs: ESLint and prettier, `tsc` and the
  `.sfc.html` type checker over the TypeScript, ruff and pyright (strict) over
  the Python, the build, the Python tests with branch coverage (the floor is in
  `py/pyproject.toml`), and the Playwright tests in Chromium and WebKit, with
  the coverage of `ts/src/` they reach.
- `make fix` applies the linters' fixes and formatting.
- `make dist` writes the npm package to `ts/dist`: the browser bundle, the
  Node bundle, and the type declarations, all ES modules. It also copies
  the browser bundle into the Python package, `py/mumulib/browser`, which
  the wheel ships and every app serves at `/mumulib/browser/`.
- `make build` is `make dist`, and builds the pages Python serves,
  `ts/pages`, into `ts/build/pages`, as `make pages` does alone.
- `make run` starts the example servers in the background and returns: Vite
  on port 5750, serving `ts/fixtures` from source; a Python fixture from
  `py/fixtures` on port 5758 -- `hello` unless `SERVER` names another, as in
  `make run SERVER=notes` -- in development, `MUMULIB_DEVELOPMENT=1`; and the
  Vite dev server of the pages it serves, on 5757, which the Python example
  passes its pages' modules on to. Each reloads as its code changes. The
  Python example is served by Hypercorn: plain HTTP on 5758, and HTTPS on
  5759 once there is a certificate -- the `certs` target makes one with
  mkcert -- over which browsers speak HTTP/2: every request and change
  stream of every tab on one connection, where HTTP/1.1 allows six.
  `make tail` follows their logs, in `var/log`; `make stop` stops whatever
  holds any of the ports; and `make dev` is run and tail together.
- `make server` runs the Python example alone, in the foreground, and
  `make production` runs it in production, its pages built, with no Vite.
- `make check` and `make run` write each example component's declarations,
  `<name>.sfc.html.d.ts`, so tsc and editors know its class. They are made
  from the components, and git ignores them.

Each half keeps its own dependencies: `ts/package-lock.json`, installed with
`npm ci`, and `py/uv.lock`, in `py/.venv`. Run `uv lock --project py` after
intentionally editing the Python dependencies.
