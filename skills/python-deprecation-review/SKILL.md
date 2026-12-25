---
name: python-deprecation-review
description: Review a Python library change that deprecates a public API. Use when adding a warning, changing a compatibility wrapper, or checking that callers can migrate before removal.
---

# Python deprecation review

## Steps

1. Find the old entry point, its replacement, and the library's support policy. Check the release notes for the first warning and the earliest promised removal. Report an unknown date as unknown.
2. Identify who must act. Use `DeprecationWarning` for developers calling a library and `FutureWarning` for application end users. Check any project-specific subclass. The message should name the old API and show the replacement.
3. Call the public API from a small consumer file. Run the focused test with `python -W always -m unittest <test_module>` so default filters cannot hide the warning. Check its filename and line against the caller's traceback. A direct wrapper usually needs `stacklevel=2`. If a helper emits the warning, follow the extra frames and test each public route.
4. Show one before/after call with the same inputs. Map renamed arguments and defaults explicitly. Check the result, exceptions and observable side effects that callers rely on.
5. Keep a regression test for the old call throughout the deprecation window. Assert the category, useful message, caller location and old behavior. Run the replacement with the warning promoted to an error. Keep filters local to the test.

## Worked example

On Python 3.11, migrate `unittest.makeSuite(Sample)` to `unittest.TestLoader().loadTestsFromTestCase(Sample)` for default discovery. A custom test prefix needs a matching `loader.testMethodPrefix`.

Save as `test_migration.py` and run `python -m unittest test_migration` on Python 3.11.

```python
import linecache
import unittest
import warnings


class Sample(unittest.TestCase):
    def test_value(self):
        self.assertEqual(2 + 2, 4)


class Migration(unittest.TestCase):
    def test_discovery(self):
        with self.assertWarnsRegex(DeprecationWarning, "loadTestsFromTestCase") as warning:
            old = unittest.makeSuite(Sample)
        self.assertEqual(warning.filename, __file__)
        self.assertIn("unittest.makeSuite(Sample)", linecache.getline(__file__, warning.lineno))
        with warnings.catch_warnings():
            warnings.simplefilter("error", DeprecationWarning)
            new = unittest.TestLoader().loadTestsFromTestCase(Sample)
        self.assertEqual(list(old), [Sample("test_value")])
        self.assertEqual(list(new), [Sample("test_value")])
```

## Output

Report the API and version window, warning category and observed `file:line`, migration example, and test command with its result. For each failure, give the smallest reproducer and the expected behavior. Flag any untested version or public route.
