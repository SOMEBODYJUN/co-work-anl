"""Extract only reviewable, unmodified Qlib source and the tests/documents used here."""
import gzip
import hashlib
import pathlib
import sys
import tarfile

archive = pathlib.Path(sys.argv[1])
if hashlib.sha256(archive.read_bytes()).hexdigest() != '2630d3b12feaef95665c2f2127814768593e6850847a88bf4a7ddf8b4dbadec1':
    raise SystemExit("unexpected codeload archive, verify tag/commit and contents")
keep = {
    'LICENSE', 'README.md', 'pyproject.toml', 'setup.py', 'MANIFEST.in',
    'docs/component/data.rst', 'docs/component/workflow.rst', 'docs/component/recorder.rst',
    'tests/conftest.py', 'tests/pytest.ini', 'tests/data_mid_layer_tests/test_handler.py',
    'tests/data_mid_layer_tests/test_processor.py', 'tests/test_workflow.py',
    'tests/misc/test_index_data.py',
}
with tarfile.open(archive) as source, open('qlib-source.tar.gz', 'wb') as out:
    with gzip.GzipFile(fileobj=out, mode='wb', mtime=0) as gz, tarfile.open(fileobj=gz, mode='w') as pack:
        for item in source:
            if not item.isfile():
                continue
            rel = item.name.split('/', 1)[1]
            if rel in keep or rel.startswith('qlib/'):
                pack.addfile(item, source.extractfile(item))
                keep.discard(rel)
if keep:
    raise ValueError(f'missing upstream files: {keep}')
