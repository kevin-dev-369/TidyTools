# TidyTools

```sh
python tidytools.py /path/to/folder
python tidytools.py
```

A read-only directory summary CLI. Requires Python 3.8+ and only the standard library. With no argument, it inspects the current directory.

Output is JSON containing total file count, total bytes, and counts and bytes grouped by extension. Extension keys are sorted and lowercase; `archive.tar.gz` belongs to `.gz`. Files without an extension, including `.env`, use the empty key `""`.

Only immediate regular files are counted. Subdirectories and symbolic links are ignored. Nothing is moved, renamed, or deleted. Sizes are logical file sizes, not disk usage. Unreadable or missing directories produce an error and exit status 2; successful runs exit 0.

## Tests

```sh
python -m unittest -v
```

Tests use temporary directories and do not depend on timestamps or time zones.

Maintained by Maria Webb, Tangerang.
