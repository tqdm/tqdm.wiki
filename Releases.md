# [tqdm/tqdm](https://github.com/tqdm/tqdm) Releases

## [v4.70.2](https://github.com/tqdm/tqdm/releases/tag/v4.70.2) <small><small>(2026-12-15)</small></small>

- 🧯 misc `envwrap` fixes
  + positional overrides in  ([#1982] <- [#1980])
  + test required parameters ([#1946])
  + support for `TQDM_DISABLE=None` & misc fixes ([#1976])
- 🛠 `contrib.logging` skip non-console handlers ([#1984], [#1807], [#1691] <- [#1501])
- ⚠️ drop redundant `kwargs` copies ([#1976])
- 🛠 misc docs & framework updates
  + OSSF improvements & scorecard weekly cron
  + explicit `contents` CI permissions
  + `dist/*whl.intoto.jsonl` release attestation
  + update security contact
  + update badges
  + rename `.meta` sources
  + support Python 3.10-3.15 ([#1976])
  + reduce test flakiness & patch `asv` ([#1976] <- [#1808])
  + bump `tox`, `prospector`, `pre-commit` hooks
  + fix `docker push`

[#1982]: https://github.com/tqdm/tqdm/issues/1982
[#1980]: https://github.com/tqdm/tqdm/issues/1980
[#1946]: https://github.com/tqdm/tqdm/issues/1946
[#1976]: https://github.com/tqdm/tqdm/issues/1976
[#1984]: https://github.com/tqdm/tqdm/issues/1984
[#1807]: https://github.com/tqdm/tqdm/issues/1807
[#1691]: https://github.com/tqdm/tqdm/issues/1691
[#1501]: https://github.com/tqdm/tqdm/issues/1501
[#1976]: https://github.com/tqdm/tqdm/issues/1976
[#1976]: https://github.com/tqdm/tqdm/issues/1976
[#1976]: https://github.com/tqdm/tqdm/issues/1976
[#1808]: https://github.com/tqdm/tqdm/issues/1808

## [v4.70.1](https://github.com/tqdm/tqdm/releases/tag/v4.70.1) <small><small>(2026-09-11)</small></small>

- 🧯 `contrib.concurrent`: fix no-len iterables ([#1830] <- [#1828])
- 🔍 tests: major overhaul ([#1819])
- 🔨 update AI policy in PR template
- 🧹 misc lint & tidy
- 🛠 CI: bump workflow actions & pre-commit hooks

[#1830]: https://github.com/tqdm/tqdm/issues/1830
[#1828]: https://github.com/tqdm/tqdm/issues/1828
[#1819]: https://github.com/tqdm/tqdm/issues/1819

## [v4.70.0](https://github.com/tqdm/tqdm/releases/tag/v4.70.0) <small><small>(2026-07-27)</small></small>

- 🎉 `contrib.concurrent`: major improvements
  + support `process_map(mp_context, max_tasks_per_child)`, `thread_map(thread_name_prefix)` ([#1265])
  + fix `total` based on shortest iterable length ([#1473])
  + use default `max_workers` ([#1543] <- [#1530], [#1518])
  + support `timeout`, `buffersize` ([#1576])
  + improve ETA ([#1708] <- [#1161])
  + update `as_completed` ([#1709] <- [#1565])
  + add `tqdm.concurrent.intepreter_map` ([#1777])
- 🎉 `asyncio`: support iterables with only `__aiter__` ([#1714] <- [#1686])
- 🎉 support `reset(float("inf"))` ([#1783] <- [#1781], [#651])
- 🛠 framework: test & reduce wheel size ([#1782])

[#1265]: https://github.com/tqdm/tqdm/issues/1265
[#1473]: https://github.com/tqdm/tqdm/issues/1473
[#1543]: https://github.com/tqdm/tqdm/issues/1543
[#1530]: https://github.com/tqdm/tqdm/issues/1530
[#1518]: https://github.com/tqdm/tqdm/issues/1518
[#1576]: https://github.com/tqdm/tqdm/issues/1576
[#1708]: https://github.com/tqdm/tqdm/issues/1708
[#1161]: https://github.com/tqdm/tqdm/issues/1161
[#1709]: https://github.com/tqdm/tqdm/issues/1709
[#1565]: https://github.com/tqdm/tqdm/issues/1565
[#1777]: https://github.com/tqdm/tqdm/issues/1777
[#1714]: https://github.com/tqdm/tqdm/issues/1714
[#1686]: https://github.com/tqdm/tqdm/issues/1686
[#1783]: https://github.com/tqdm/tqdm/issues/1783
[#1781]: https://github.com/tqdm/tqdm/issues/1781
[#651]: https://github.com/tqdm/tqdm/issues/651
[#1782]: https://github.com/tqdm/tqdm/issues/1782

## [v4.69.1](https://github.com/tqdm/tqdm/releases/tag/v4.69.1) <small><small>(2026-07-24)</small></small>

- 🛠 `contrib.logging`: preserve filters ([#1775] <- [#1581])
- 🧯 `rich`: misc fixes ([#1773])
  + support generators (without `len`) ([#1391])
  + fix potential `AttributeError` on exit ([#1674])
- 🧯 fix `total=float('inf')` ([#1781] <- [#651])
- 🧯 fix potential `AttributeError` on exit ([#1778] <- [#1668], [#1537], [#261])
- 🧯 fix minor docs typos ([#1780], [#1746])

[#1775]: https://github.com/tqdm/tqdm/issues/1775
[#1581]: https://github.com/tqdm/tqdm/issues/1581
[#1773]: https://github.com/tqdm/tqdm/issues/1773
[#1391]: https://github.com/tqdm/tqdm/issues/1391
[#1674]: https://github.com/tqdm/tqdm/issues/1674
[#1781]: https://github.com/tqdm/tqdm/issues/1781
[#651]: https://github.com/tqdm/tqdm/issues/651
[#1778]: https://github.com/tqdm/tqdm/issues/1778
[#1668]: https://github.com/tqdm/tqdm/issues/1668
[#1537]: https://github.com/tqdm/tqdm/issues/1537
[#261]: https://github.com/tqdm/tqdm/issues/261
[#1780]: https://github.com/tqdm/tqdm/issues/1780
[#1746]: https://github.com/tqdm/tqdm/issues/1746

## [v4.69.0](https://github.com/tqdm/tqdm/releases/tag/v4.69.0) <small><small>(2026-07-17)</small></small>

- 🎉 add `tqdm.asyncio.gather(..., return_exceptions=False)` ([#1776], [#1671] <- [#1286])
- 🛠 misc minor framework updates
  + bump workflow actions & pre-commit hooks

[#1776]: https://github.com/tqdm/tqdm/issues/1776
[#1671]: https://github.com/tqdm/tqdm/issues/1671
[#1286]: https://github.com/tqdm/tqdm/issues/1286

## [v4.68.4](https://github.com/tqdm/tqdm/releases/tag/v4.68.4) <small><small>(2026-07-07)</small></small>

- 🔨 trim to `ncols` even when `'{bar}' not in bar_format` ([#1717], [#1767] <- [#1658])
- 🧯 fix `tqdm.write` when `stdout=None` ([#1768] <- [#1654])

[#1717]: https://github.com/tqdm/tqdm/issues/1717
[#1767]: https://github.com/tqdm/tqdm/issues/1767
[#1658]: https://github.com/tqdm/tqdm/issues/1658
[#1768]: https://github.com/tqdm/tqdm/issues/1768
[#1654]: https://github.com/tqdm/tqdm/issues/1654

## [v4.68.3](https://github.com/tqdm/tqdm/releases/tag/v4.68.3) <small><small>(2026-06-17)</small></small>

- 🔨 `utils`: delay `os.get_terminal_size` ([#1763] <- [#1760])
- 🎉 `autonotebook`: support QtConsole, Spyder, JupyterLite ([#1763], [#1628], [#1559] <- [#1283], [#1098], [#512])
- 📘 minor docs updates
  + fix typo ([#1762])
  + use `git-fame`
- 🛠 misc minor framework updates
  + fix & update CI build
  + pre-commit: add docs & metadata generation
  + move `tox.ini` -> `pyproject.toml`, move `tox-gh-actions` -> `tox-gh`
  + add Python 3.14, drop 3.7 support

[#1763]: https://github.com/tqdm/tqdm/issues/1763
[#1760]: https://github.com/tqdm/tqdm/issues/1760
[#1763]: https://github.com/tqdm/tqdm/issues/1763
[#1628]: https://github.com/tqdm/tqdm/issues/1628
[#1559]: https://github.com/tqdm/tqdm/issues/1559
[#1283]: https://github.com/tqdm/tqdm/issues/1283
[#1098]: https://github.com/tqdm/tqdm/issues/1098
[#512]: https://github.com/tqdm/tqdm/issues/512
[#1762]: https://github.com/tqdm/tqdm/issues/1762

## [v4.68.2](https://github.com/tqdm/tqdm/releases/tag/v4.68.2) <small><small>(2026-06-09)</small></small>

- 🧯 revert accidental change to `ascii` default (fixes [#1760])
  + `UnicodeEncodeError: 'charmap' codec can't encode characters in position 6-7: character maps to <undefined>` can be fixed by installing `tqdm!=4.68.0,!=4.68.1`
- 📘 misc docs updates
  + fix links
  + replace stray `rst` -> `md` syntax
  + consistent "progress bar" terminology ([#1737])
- 🧯 tests: fix coverage (fixes [#1760])

[#1760]: https://github.com/tqdm/tqdm/issues/1760
[#1737]: https://github.com/tqdm/tqdm/issues/1737
[#1760]: https://github.com/tqdm/tqdm/issues/1760

## [v4.68.1](https://github.com/tqdm/tqdm/releases/tag/v4.68.1) <small><small>(2026-06-05)</small></small>

- 🔨 set name of monitor thread ([#1669], [#1752] <- [#1435])
- 🧯 fix monitor thread `atexit` deadlock ([#1751] <- [#528], [#627], [#1435], [#1564])
- 📘 docs: minor copyediting

[#1669]: https://github.com/tqdm/tqdm/issues/1669
[#1752]: https://github.com/tqdm/tqdm/issues/1752
[#1435]: https://github.com/tqdm/tqdm/issues/1435
[#1751]: https://github.com/tqdm/tqdm/issues/1751
[#528]: https://github.com/tqdm/tqdm/issues/528
[#627]: https://github.com/tqdm/tqdm/issues/627
[#1435]: https://github.com/tqdm/tqdm/issues/1435
[#1564]: https://github.com/tqdm/tqdm/issues/1564

## [v4.68.0](https://github.com/tqdm/tqdm/releases/tag/v4.68.0) <small><small>(2026-06-05)</small></small>

- 🔨 `utils`: simplify terminal size detection ([#1760])
- 🔨 `contrib`
  + `itertools` ([#1760])
    * add `chain`, `permutations`, `combinations`, `combinations_with_replacement`, `batched`
    * add `product(repeat=1)` keyword argument ([#1428])
  + fix `discord`, `telegram` error handling
  + fix `discord`, `slack`, `telegram` format for `total=None`
- ⚠️ soft-deprecate `tqdm.utils.envwrap` -> [`envwrap`](https://github.com/tqdm/envwrap)
- 🧯 benchmarks: fix `asv`
- 🧹 misc linting
- 🛠 misc framework updates
  + CI: migrate manual job to `pre-commit.ci`
  + bump workflow actions & pre-commit hooks

[#1760]: https://github.com/tqdm/tqdm/issues/1760
[#1760]: https://github.com/tqdm/tqdm/issues/1760
[#1428]: https://github.com/tqdm/tqdm/issues/1428

## [v4.67.3](https://github.com/tqdm/tqdm/releases/tag/v4.67.3) <small><small>(2026-02-03)</small></small>

- 🧯 fix py3.7 dependencies ([#1706] <- [#1705])

[#1706]: https://github.com/tqdm/tqdm/issues/1706
[#1705]: https://github.com/tqdm/tqdm/issues/1705

## [v4.67.2](https://github.com/tqdm/tqdm/releases/tag/v4.67.2) <small><small>(2026-01-30)</small></small>

- 🎉 support `pandas>=3` ([#1703] <- [#1701], [#1650], [#1700])
- 🧯 fix `format_interval` for negative numbers ([#1703])
- 🧹 misc linting
- 🛠 framework updates ([#1704])
  + bump CI workflow & `pre-commit` dependencies
  + add `pyupgrade`
  + add py3.13 support
  + fix py3.7 tests
  + update `setuptools-scm` usage
  + support auto-dedented docstrings when building docs in py3.13
- 🔍 tests: relax flaky benchmarks

[#1703]: https://github.com/tqdm/tqdm/issues/1703
[#1701]: https://github.com/tqdm/tqdm/issues/1701
[#1650]: https://github.com/tqdm/tqdm/issues/1650
[#1700]: https://github.com/tqdm/tqdm/issues/1700
[#1703]: https://github.com/tqdm/tqdm/issues/1703
[#1704]: https://github.com/tqdm/tqdm/issues/1704

## [v4.67.1](https://github.com/tqdm/tqdm/releases/tag/v4.67.1) <small><small>(2024-11-27)</small></small>

- 🧯 fix `gui` (`matplotlib` syntax) ([#1629])
- 🛠 misc test & framework updates
  - bump `pytest-asyncio` ([#1630])
  - fix `codecov` rate limit
  - fix pybuild
  - sync dependencies

[#1629]: https://github.com/tqdm/tqdm/issues/1629
[#1630]: https://github.com/tqdm/tqdm/issues/1630

## [v4.67.0](https://github.com/tqdm/tqdm/releases/tag/v4.67.0) <small><small>(2024-11-06)</small></small>

- 🔨 `contrib.discord`: replace `disco-py` with `requests` ([#1536])

[#1536]: https://github.com/tqdm/tqdm/issues/1536

## [v4.66.6](https://github.com/tqdm/tqdm/releases/tag/v4.66.6) <small><small>(2024-10-28)</small></small>

- ⛑ cli: zip-safe `--manpath`, `--comppath` ([#1627])
- 🛠 misc framework updates ([#1627])
  + fix `pytest` `DeprecationWarning`
  + fix `snapcraft` build
  + fix `nbval` `DeprecationWarning`
  + update & tidy workflows
  + bump pre-commit
  + docs: update URLs

[#1627]: https://github.com/tqdm/tqdm/issues/1627
[#1627]: https://github.com/tqdm/tqdm/issues/1627

## [v4.66.5](https://github.com/tqdm/tqdm/releases/tag/v4.66.5) <small><small>(2024-08-03)</small></small>

- 🎉 support `ncols` auto-detection on FreeBSD ([#1602] <- [casperdcl/git-fame#98])
- 🧯 fix Python 3.13 CLI ([#1594] <- [#1585])
- 🧯 fix Python 3.13 tests ([#1595] <- [python/cpython#117536#issuecomment-2036883124])
- 🛠 misc framework updates ([#1602])
  + add official Python 3.12 support
  + bump deps ([NiklasRosenstein/pydoc-markdown#329], [tikitu/jsmin#44])

[#1602]: https://github.com/tqdm/tqdm/issues/1602
[casperdcl/git-fame#98]: https://github.com/casperdcl/git-fame/issues/98
[#1594]: https://github.com/tqdm/tqdm/issues/1594
[#1585]: https://github.com/tqdm/tqdm/issues/1585
[#1595]: https://github.com/tqdm/tqdm/issues/1595
[python/cpython#117536#issuecomment-2036883124]: https://github.com/python/cpython/issues/117536#issuecomment-2036883124
[#1602]: https://github.com/tqdm/tqdm/issues/1602
[NiklasRosenstein/pydoc-markdown#329]: https://github.com/NiklasRosenstein/pydoc-markdown/issues/329
[tikitu/jsmin#44]: https://github.com/tikitu/jsmin/issues/44

## [v4.66.4](https://github.com/tqdm/tqdm/releases/tag/v4.66.4) <small><small>(2024-05-02)</small></small>

- 🧯 `rich`: fix completion ([#1395] <- [#1306])
- 🧹 minor framework updates & code tidy ([#1578])

[#1395]: https://github.com/tqdm/tqdm/issues/1395
[#1306]: https://github.com/tqdm/tqdm/issues/1306
[#1578]: https://github.com/tqdm/tqdm/issues/1578

## [v4.66.3](https://github.com/tqdm/tqdm/releases/tag/v4.66.3) <small><small>(2024-05-02)</small></small>

- 🧯 `cli`: `eval` safety (fixes CVE-2024-34062, GHSA-g7vv-2v7x-gj9p)

## [v4.66.2](https://github.com/tqdm/tqdm/releases/tag/v4.66.2) <small><small>(2024-02-10)</small></small>

- 🎉 `pandas`: add `DataFrame.progress_map` ([#1549])
- 🧯 `notebook`: fix HTML padding ([#1506])
- 🧯 `keras`: fix resuming training when `verbose>=2` ([#1508])
- 🧯 fix `format_num` negative fractions missing leading zero ([#1548])
- 🧯 fix Python 3.12 `DeprecationWarning` on `import` ([#1519])
- 🧹 linting: use f-strings ([#1549])
- 🔍 update tests ([#1549])
  + fix `pandas` warnings
  + fix `asv` ([airspeed-velocity/asv#1323])
  + fix macos `notebook` docstring indentation
- 🛠 CI: bump actions ([#1549])

[#1549]: https://github.com/tqdm/tqdm/issues/1549
[#1506]: https://github.com/tqdm/tqdm/issues/1506
[#1508]: https://github.com/tqdm/tqdm/issues/1508
[#1548]: https://github.com/tqdm/tqdm/issues/1548
[#1519]: https://github.com/tqdm/tqdm/issues/1519
[#1549]: https://github.com/tqdm/tqdm/issues/1549
[#1549]: https://github.com/tqdm/tqdm/issues/1549
[airspeed-velocity/asv#1323]: https://github.com/airspeed-velocity/asv/issues/1323
[#1549]: https://github.com/tqdm/tqdm/issues/1549

## [v4.66.1](https://github.com/tqdm/tqdm/releases/tag/v4.66.1) <small><small>(2023-08-10)</small></small>

- 🧯 fix `utils.envwrap` types ([#1493] <- [#1491], [#1320] <- [#966], [#1319])
  + e.g. cloudwatch & kubernetes workaround: `export TQDM_POSITION=-1`
- ⚠️ drop mentions of unsupported Python versions

[#1493]: https://github.com/tqdm/tqdm/issues/1493
[#1491]: https://github.com/tqdm/tqdm/issues/1491
[#1320]: https://github.com/tqdm/tqdm/issues/1320
[#966]: https://github.com/tqdm/tqdm/issues/966
[#1319]: https://github.com/tqdm/tqdm/issues/1319

## [v4.66.0](https://github.com/tqdm/tqdm/releases/tag/v4.66.0) <small><small>(2023-08-09)</small></small>

- 🔨 environment variables to override defaults (`TQDM_*`) ([#1491] <- [#1061], [#950] <- [#614], [#1318], [#619], [#612], [#370])
  + e.g. in CI jobs, `export TQDM_MININTERVAL=5` to avoid log spam
  + add tests & docs for `tqdm.utils.envwrap`
- 🧯 fix & update CLI completion
- 🧯 fix & update API docs
- 🧹 minor code tidy: replace `os.path` => `pathlib.Path`
- 🧯 fix docs image hosting
- 🛠 release with CI bot account again ([cli/cli#6680])

[#1491]: https://github.com/tqdm/tqdm/issues/1491
[#1061]: https://github.com/tqdm/tqdm/issues/1061
[#950]: https://github.com/tqdm/tqdm/issues/950
[#614]: https://github.com/tqdm/tqdm/issues/614
[#1318]: https://github.com/tqdm/tqdm/issues/1318
[#619]: https://github.com/tqdm/tqdm/issues/619
[#612]: https://github.com/tqdm/tqdm/issues/612
[#370]: https://github.com/tqdm/tqdm/issues/370
[cli/cli#6680]: https://github.com/cli/cli/issues/6680

## [v4.65.2](https://github.com/tqdm/tqdm/releases/tag/v4.65.2) <small><small>(2023-08-08)</small></small>

- 📘 exclude `examples` from distributed wheel ([#1492])

[#1492]: https://github.com/tqdm/tqdm/issues/1492

## [v4.65.1](https://github.com/tqdm/tqdm/releases/tag/v4.65.1) <small><small>(2023-08-08)</small></small>

- 🔨 migrate `setup.{cfg,py}` => `pyproject.toml` ([#1490])
  + fix `asv` benchmarks
  + update docs
- 🧯 fix snap build ([#1490])
- 🧯 fix & update tests ([#1490])
  + fix flaky notebook tests
  + bump `pre-commit`
  + bump workflow actions

[#1490]: https://github.com/tqdm/tqdm/issues/1490
[#1490]: https://github.com/tqdm/tqdm/issues/1490
[#1490]: https://github.com/tqdm/tqdm/issues/1490

## [v4.65.0](https://github.com/tqdm/tqdm/releases/tag/v4.65.0) <small><small>(2023-03-03)</small></small>

- ⚠️ add Python 3.11 and drop Python 3.6 support ([#1439], [#1419], [#502] <- [#720], [#620])
- 🧹 misc code & docs tidy
- 🧯 fix & update CI workflows & tests

[#1439]: https://github.com/tqdm/tqdm/issues/1439
[#1419]: https://github.com/tqdm/tqdm/issues/1419
[#502]: https://github.com/tqdm/tqdm/issues/502
[#720]: https://github.com/tqdm/tqdm/issues/720
[#620]: https://github.com/tqdm/tqdm/issues/620

## [v4.64.1](https://github.com/tqdm/tqdm/releases/tag/v4.64.1) <small><small>(2022-09-03)</small></small>

- 🎉 support `ipywidgets>=8`  ([#1366], [#1361] <- [#1310], [#1359], [#1360], [#1364])
  + fix jupyter lab display
  + update notebook tests

[#1366]: https://github.com/tqdm/tqdm/issues/1366
[#1361]: https://github.com/tqdm/tqdm/issues/1361
[#1310]: https://github.com/tqdm/tqdm/issues/1310
[#1359]: https://github.com/tqdm/tqdm/issues/1359
[#1360]: https://github.com/tqdm/tqdm/issues/1360
[#1364]: https://github.com/tqdm/tqdm/issues/1364

## [v4.64.0](https://github.com/tqdm/tqdm/releases/tag/v4.64.0) <small><small>(2022-04-04)</small></small>

- 🎉 add `contrib.slack` ([#1313])

[#1313]: https://github.com/tqdm/tqdm/issues/1313

## [v4.63.2](https://github.com/tqdm/tqdm/releases/tag/v4.63.2) <small><small>(2022-04-04)</small></small>

- 🎉 `rich`: expose `options` kwargs ([#1282])
- 🔨 `autonotebook`: re-enable VSCode ([#1309])
- 📘 misc docs typos ([#1301], [#1299])
- 🔨 update dev dependencies ([#1311])

[#1282]: https://github.com/tqdm/tqdm/issues/1282
[#1309]: https://github.com/tqdm/tqdm/issues/1309
[#1301]: https://github.com/tqdm/tqdm/issues/1301
[#1299]: https://github.com/tqdm/tqdm/issues/1299
[#1311]: https://github.com/tqdm/tqdm/issues/1311

## [v4.63.1](https://github.com/tqdm/tqdm/releases/tag/v4.63.1) <small><small>(2022-03-23)</small></small>

- 🧯 fix stderr/stdout missing `flush()` ([#1248] <- [#1177])
- ⚡ misc speed improvements/optimisations

[#1248]: https://github.com/tqdm/tqdm/issues/1248
[#1177]: https://github.com/tqdm/tqdm/issues/1177

## [v4.63.0](https://github.com/tqdm/tqdm/releases/tag/v4.63.0) <small><small>(2022-02-28)</small></small>

- 🎉 add `__reversed__()`
- 🎉 add efficient `__contains__()`
- ⚡ improve CLI startup time (replace `pkg_resources` => `importlib`)
- ⚠️ `tqdm.autonotebook` warning & `std` fallback on missing `ipywidgets` ([#1218] <- [#1082], [#1217])
- ⚠️ warn on positional CLI arguments
- 🛠 misc build/test framework updates
  + enable `py3.10` tests
  + add `conda` dependencies
  + update pre-commit hooks
  + fix `pytest` config (`nbval`, `asyncio`)
  + fix dependencies & tests
  + fix site deployment

[#1218]: https://github.com/tqdm/tqdm/issues/1218
[#1082]: https://github.com/tqdm/tqdm/issues/1082
[#1217]: https://github.com/tqdm/tqdm/issues/1217

## [v4.62.3](https://github.com/tqdm/tqdm/releases/tag/v4.62.3) <small><small>(2021-09-20)</small></small>

- 🧯 fix minor typo ([#1246])
- 🧯 minor example fix ([#1246])
- ⚒ misc tidying & refactoring
- 🛠 misc build/dev framework updates
  + update dependencies
  + update linters
  + update docs deployment branches
- 🛠 misc test/ci updates
  + test forks
  + tidy OS & Python version tests
  + bump primary python version 3.7 => 3.8
  + beta py3.10 testing
  + fix py2.7 tests
  + better timeout handling

[#1246]: https://github.com/tqdm/tqdm/issues/1246
[#1246]: https://github.com/tqdm/tqdm/issues/1246

## [v4.62.2](https://github.com/tqdm/tqdm/releases/tag/v4.62.2) <small><small>(2021-08-23)</small></small>

- 🧯 fix notebook memory leak ([#1216])
- 🧯 fix `contrib.concurrent` with generators ([#1233] <- [#1231])

[#1216]: https://github.com/tqdm/tqdm/issues/1216
[#1233]: https://github.com/tqdm/tqdm/issues/1233
[#1231]: https://github.com/tqdm/tqdm/issues/1231

## [v4.62.1](https://github.com/tqdm/tqdm/releases/tag/v4.62.1) <small><small>(2021-08-14)</small></small>

- 🛠 `contrib.logging`: inherit existing handler output stream ([#1191])
- 🧯 fix `PermissionError` by using `weakref` in `DisableOnWriteError` ([#1207])
- 🧯 fix `contrib.telegram` creation rate limit handling ([#1223], [#1221] <- [#1220], [#1076])
- 🧯 tests: fix py27 `keras` dependencies ([#1222])
- 🧹 misc tidy: use relative imports ([#1222])
- 📘 minor documentation updates ([#1222])

[#1191]: https://github.com/tqdm/tqdm/issues/1191
[#1207]: https://github.com/tqdm/tqdm/issues/1207
[#1223]: https://github.com/tqdm/tqdm/issues/1223
[#1221]: https://github.com/tqdm/tqdm/issues/1221
[#1220]: https://github.com/tqdm/tqdm/issues/1220
[#1076]: https://github.com/tqdm/tqdm/issues/1076
[#1222]: https://github.com/tqdm/tqdm/issues/1222
[#1222]: https://github.com/tqdm/tqdm/issues/1222
[#1222]: https://github.com/tqdm/tqdm/issues/1222

## [v4.62.0](https://github.com/tqdm/tqdm/releases/tag/v4.62.0) <small><small>(2021-07-30)</small></small>

- 🔨 `asyncio.gather` API consistency with stdlib ([#1212])
- 🧯 fix shutdown exception ([#1209] <- [#1198])
- 🛠 misc build framework updates ([#1209])
- ⚡ add [GH Sponsors](https://github.com/sponsors/tqdm/dashboard/tiers?frequency=one-time) & [merch](https://tqdm.github.io/merch) links

[#1212]: https://github.com/tqdm/tqdm/issues/1212
[#1209]: https://github.com/tqdm/tqdm/issues/1209
[#1198]: https://github.com/tqdm/tqdm/issues/1198
[#1209]: https://github.com/tqdm/tqdm/issues/1209

## [v4.61.2](https://github.com/tqdm/tqdm/releases/tag/v4.61.2) <small><small>(2021-07-16)</small></small>

- 🔨 install `colorama` on Windows ([#1139], [#454])
- 🎉 add telegram support for `leave=False` ([#1189])
- 🎉 support `pandas==1.3.0` ([#1199])
- 🧯 fix `keras` potential `AttributeError` ([#1184] <- [#1183])
- 🧯 fix py3.10 `asyncio` tests ([#1176])
- 🔨 flush `stdout`/`err` before first render ([#1177])
- 🛠 misc minor build & test framework updates ([#1180])

[#1139]: https://github.com/tqdm/tqdm/issues/1139
[#454]: https://github.com/tqdm/tqdm/issues/454
[#1189]: https://github.com/tqdm/tqdm/issues/1189
[#1199]: https://github.com/tqdm/tqdm/issues/1199
[#1184]: https://github.com/tqdm/tqdm/issues/1184
[#1183]: https://github.com/tqdm/tqdm/issues/1183
[#1176]: https://github.com/tqdm/tqdm/issues/1176
[#1177]: https://github.com/tqdm/tqdm/issues/1177
[#1180]: https://github.com/tqdm/tqdm/issues/1180

## [v4.61.1](https://github.com/tqdm/tqdm/releases/tag/v4.61.1) <small><small>(2021-06-12)</small></small>

- 🧯 fix `utils._screen_shape_linux()` sometimes raising `ValueError` ([#1174])
- 🛠 minor build/CI framework updates ([#1175])
- 📘 minor documentation updates
  - fix typo ([#1178])
  - link to [merch](https://tqdm.github.io/merch)! :billed_cap: :shirt:

[#1174]: https://github.com/tqdm/tqdm/issues/1174
[#1175]: https://github.com/tqdm/tqdm/issues/1175
[#1178]: https://github.com/tqdm/tqdm/issues/1178

## [v4.61.0](https://github.com/tqdm/tqdm/releases/tag/v4.61.0) <small><small>(2021-05-24)</small></small>

- 🎉 `keras` support for `initial_epoch` ([#1150] <- [#1138])
- 📘 misc documentation updates
  + update & shorten URLs ([#1163])
  + fix typos ([#1162])
- 🧯 fix & update tests ([#1163])
- 🛠 minor framework updates ([#1163])

[#1150]: https://github.com/tqdm/tqdm/issues/1150
[#1138]: https://github.com/tqdm/tqdm/issues/1138
[#1163]: https://github.com/tqdm/tqdm/issues/1163
[#1162]: https://github.com/tqdm/tqdm/issues/1162
[#1163]: https://github.com/tqdm/tqdm/issues/1163
[#1163]: https://github.com/tqdm/tqdm/issues/1163

## [v4.60.0](https://github.com/tqdm/tqdm/releases/tag/v4.60.0) <small><small>(2021-04-06)</small></small>

- 🛠 add `contrib.logging` helpers for redirecting to `tqdm.write()` ([#1155] <- [#786])
- 🎉 support `delay` in `notebook` ([#1142])
- 🧯 fix `contrib.tmap`, `tzip` not using `tqdm_class` ([#1148])
- 🔍 add `notebook` tests ([#1143])
- 🧯 updates & misc minor fixes for documentation

[#1155]: https://github.com/tqdm/tqdm/issues/1155
[#786]: https://github.com/tqdm/tqdm/issues/786
[#1142]: https://github.com/tqdm/tqdm/issues/1142
[#1148]: https://github.com/tqdm/tqdm/issues/1148
[#1143]: https://github.com/tqdm/tqdm/issues/1143

## [v4.59.0](https://github.com/tqdm/tqdm/releases/tag/v4.59.0) <small><small>(2021-03-05)</small></small>

- 🎉 add `tqdm.dask.TqdmCallback` ([#1079], [#279] <- [#278])
- 🎉 add `asyncio.gather()` ([#1136])
- 🎉 add basic support for `length_hint` ([#1068])
- 🔍 add & update tests
- 📘 misc documentation updates ([#1132])
  + update contributing guide
  + update URLs
  + bash completion: add missing `--delay`
- 🧹 misc code tidy
  - add `[notebook]` extra ([#1135])

[#1079]: https://github.com/tqdm/tqdm/issues/1079
[#279]: https://github.com/tqdm/tqdm/issues/279
[#278]: https://github.com/tqdm/tqdm/issues/278
[#1136]: https://github.com/tqdm/tqdm/issues/1136
[#1068]: https://github.com/tqdm/tqdm/issues/1068
[#1132]: https://github.com/tqdm/tqdm/issues/1132
[#1135]: https://github.com/tqdm/tqdm/issues/1135

## [v4.58.0](https://github.com/tqdm/tqdm/releases/tag/v4.58.0) <small><small>(2021-02-25)</small></small>

- 🎉 add start `delay` in seconds ([#836] <- [#1069], [#704])
- 🔍 add tests
- 🧹 misc code tidy ([#1130])
- 📘 misc documentation updates

[#836]: https://github.com/tqdm/tqdm/issues/836
[#1069]: https://github.com/tqdm/tqdm/issues/1069
[#704]: https://github.com/tqdm/tqdm/issues/704
[#1130]: https://github.com/tqdm/tqdm/issues/1130

## [v4.57.0](https://github.com/tqdm/tqdm/releases/tag/v4.57.0) <small><small>(2021-02-18)</small></small>

- 🎉 add line buffering for `DummyTqdmFile` ([#960])
- 🧯 fix & update demo notebook ([#1127])
- 🧯 fix py3 urllib examples ([#1127])
- ⚠️ suppress deprecated `pandas` warnings ([#824], [#1094])
- 🛠 misc framework updates
- 🔍 misc tests updates
- 🧹 misc code tidy

[#960]: https://github.com/tqdm/tqdm/issues/960
[#1127]: https://github.com/tqdm/tqdm/issues/1127
[#1127]: https://github.com/tqdm/tqdm/issues/1127
[#824]: https://github.com/tqdm/tqdm/issues/824
[#1094]: https://github.com/tqdm/tqdm/issues/1094

## [v4.56.2](https://github.com/tqdm/tqdm/releases/tag/v4.56.2) <small><small>(2021-02-10)</small></small>

- 🧯 fix attribute errors when disabled ([#1126])
  + `reset()` ([#1125])
  + `unpause()`
- 🔍 add tests

[#1126]: https://github.com/tqdm/tqdm/issues/1126
[#1125]: https://github.com/tqdm/tqdm/issues/1125

## [v4.56.1](https://github.com/tqdm/tqdm/releases/tag/v4.56.1) <small><small>(2021-02-09)</small></small>

- 🧯 fix `repr()` & `format_dict` when disabled ([#1113] <- [#624])
- 🔨 rename `__repr__()` => `__str__()`
- 📘 minor documentation updates﻿ ([#1113])
  + fix Binder demo notebook ([#1119])
  + remove explicit Dockerfile
  + move some images to external repo
- 🔍 add & update tests

[#1113]: https://github.com/tqdm/tqdm/issues/1113
[#624]: https://github.com/tqdm/tqdm/issues/624
[#1113]: https://github.com/tqdm/tqdm/issues/1113
[#1119]: https://github.com/tqdm/tqdm/issues/1119

## [v4.56.0](https://github.com/tqdm/tqdm/releases/tag/v4.56.0) <small><small>(2021-01-11)</small></small>

- 🎉 add `tqdm.tk` ([#1006])
- 🎉 add `tqdm.rich`
- 🎉 minor formatting improvements for `tqdm.gui`
- 🧯 fix `display()` inheritance/override
- 🔍 add tests
- 📘 add documentation

[#1006]: https://github.com/tqdm/tqdm/issues/1006

## [v4.55.2](https://github.com/tqdm/tqdm/releases/tag/v4.55.2) <small><small>(2021-01-09)</small></small>

- 🔍 update tests ([#1108])
  + make pre-commit `pytest` quicker
  + switch pre-commit from `make` to `python`
  + add and update (auto) formatters & CI ([#1108], [#1093])
- 📘 update contributing guidelines ([#1108])
  + fix formatting
  + test dependencies ([#1109])
- 🔨 update `.gitignore`
- 🧯 fix (auto & manual) formatting
- 🧯 fix minor detected bugs
- 🛠 misc build/CI framework upgrades

[#1108]: https://github.com/tqdm/tqdm/issues/1108
[#1108]: https://github.com/tqdm/tqdm/issues/1108
[#1093]: https://github.com/tqdm/tqdm/issues/1093
[#1108]: https://github.com/tqdm/tqdm/issues/1108
[#1109]: https://github.com/tqdm/tqdm/issues/1109

## [v4.55.1](https://github.com/tqdm/tqdm/releases/tag/v4.55.1) <small><small>(2021-01-02)</small></small>

- 🧯 fix `(Rolling|Expanding).progress_apply()` on `pandas==1.2.0` ([#1106])
- 📘 minor documentation updates

[#1106]: https://github.com/tqdm/tqdm/issues/1106

## [v4.55.0](https://github.com/tqdm/tqdm/releases/tag/v4.55.0) <small><small>(2020-12-25)</small></small>

- 🧯 fix ASCII notebook export ([#937], [#1035], [#1098])
- 🧯 fix notebook gui-mode extra spaces ([#433], [#479], [#550], [#935])
- 🎉 better ETA for early iterations ([#1101])
- 🎉 better ETA for wildly varying iteration rates ([#1102])
- 🔨 update submodule inheritance
  + `tqdm.gui`
  + `tqdm.notebook`
  + `tqdm.contrib.telegram`
  + `tqdm.contrib.discord`
- 📘 documentation updates
- ⚡ misc code optimisations
- 🔍 add tests
- 🛠 framework updates
  + build
  + CI & test
- 🧹 misc code linting/formatting

[#937]: https://github.com/tqdm/tqdm/issues/937
[#1035]: https://github.com/tqdm/tqdm/issues/1035
[#1098]: https://github.com/tqdm/tqdm/issues/1098
[#433]: https://github.com/tqdm/tqdm/issues/433
[#479]: https://github.com/tqdm/tqdm/issues/479
[#550]: https://github.com/tqdm/tqdm/issues/550
[#935]: https://github.com/tqdm/tqdm/issues/935
[#1101]: https://github.com/tqdm/tqdm/issues/1101
[#1102]: https://github.com/tqdm/tqdm/issues/1102

## [v4.54.1](https://github.com/tqdm/tqdm/releases/tag/v4.54.1) <small><small>(2020-12-05)</small></small>

- ⚠️ drop `py3.4` (no longer tested) ([#1091])
- 🛠 misc CI updates ([#1091])
  + update `snap` build & deploy method
  + bot releases

[#1091]: https://github.com/tqdm/tqdm/issues/1091
[#1091]: https://github.com/tqdm/tqdm/issues/1091

## [v4.54.0](https://github.com/tqdm/tqdm/releases/tag/v4.54.0) <small><small>(2020-11-27)</small></small>

- 🔨 get rid of `get_new` ([#1085] <- [#1084], [#509])
- ⚡ minor CI framework optimisations

[#1085]: https://github.com/tqdm/tqdm/issues/1085
[#1084]: https://github.com/tqdm/tqdm/issues/1084
[#509]: https://github.com/tqdm/tqdm/issues/509

## [v4.53.0](https://github.com/tqdm/tqdm/releases/tag/v4.53.0) <small><small>(2020-11-21)</small></small>

- 🎉 provide `get_new()` helper for mixed subclasses in nested mode ([#509])
- 🧯 fix nested `asyncio` ([#1074])
  + document async `break` hazard
- 🔍 add tests
- ⚠️ drop py2.6/3.2/3.3 and distutils (no longer tested)
  + drop py2.6 ([#502] <- [#620], [#127])
  + drop `distutils` in favour of `setuptools`/`setup.cfg` ([#723], [#721])
- 🛠 CI framework overhaul
  + drop appveyor (Windows already tested by GHA)
  + skip `devel` PRs
  + automate linting comments on failure
- 🔨 use `setuptools_scm` ([#722])
  + fix & update tests
  + fix & upgrade snap build
  + update CONTRIBUTING docs

[#509]: https://github.com/tqdm/tqdm/issues/509
[#1074]: https://github.com/tqdm/tqdm/issues/1074
[#502]: https://github.com/tqdm/tqdm/issues/502
[#620]: https://github.com/tqdm/tqdm/issues/620
[#127]: https://github.com/tqdm/tqdm/issues/127
[#723]: https://github.com/tqdm/tqdm/issues/723
[#721]: https://github.com/tqdm/tqdm/issues/721
[#722]: https://github.com/tqdm/tqdm/issues/722

## [v4.52.0](https://github.com/tqdm/tqdm/releases/tag/v4.52.0) <small><small>(2020-11-16)</small></small>

- 🔨 allow delaying `display()` to a different notebook cell ([#1059] <- [#909], [#954])
  + add `notebook` argument `display=True` (use `display=False` with `display(tqdm_object.container)`)
  + add `keras.TqdmCallback` support for initialiser arguments (use `display=False` with `tqdm_callback_object.display()`) ([#1059] <- [#1065])
  + add documentation
- 🛠 add CI on windows ([#507])
- 🛠 enable CI on OSX
- 🛠 migrate CI Travis => GHA
  + add tests for MacOS & Windows
  + add tests for py3.9 ([#1073])
  + update documentation
- 🔨 minify docker build
- 🔍 update tests
- 🧹 misc tidy

[#1059]: https://github.com/tqdm/tqdm/issues/1059
[#909]: https://github.com/tqdm/tqdm/issues/909
[#954]: https://github.com/tqdm/tqdm/issues/954
[#1059]: https://github.com/tqdm/tqdm/issues/1059
[#1065]: https://github.com/tqdm/tqdm/issues/1065
[#507]: https://github.com/tqdm/tqdm/issues/507
[#1073]: https://github.com/tqdm/tqdm/issues/1073

## [v4.51.0](https://github.com/tqdm/tqdm/releases/tag/v4.51.0) <small><small>(2020-10-25)</small></small>

- 🎉 add `{eta}` datetime `bar_format` argument ([#1055] <- [#1051])
  + e.g. `bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt} [{rate_fmt} ETA:{eta:%y-%m-%d %H:%M}{postfix}]'`
- 🧯 fix py3 CLI `--update` & `--update_to`
- 🔨 replace `nosetests` with `pytest` ([#1052], [#1045])
- 🔍 add & update tests

[#1055]: https://github.com/tqdm/tqdm/issues/1055
[#1051]: https://github.com/tqdm/tqdm/issues/1051
[#1052]: https://github.com/tqdm/tqdm/issues/1052
[#1045]: https://github.com/tqdm/tqdm/issues/1045

## [v4.50.2](https://github.com/tqdm/tqdm/releases/tag/v4.50.2) <small><small>(2020-10-08)</small></small>

- 🧯 fixed `platform.system()` causing `fork()` warnings ([#691])
- 🧯 fixed `contrib.concurrent.process_map` pickling error with `threading.RLock` ([#920])
- 📘 updated documentation & examples
- 🛠 updated CI framework
- 🔍 updated tests
- 🧹 misc code tidy

[#691]: https://github.com/tqdm/tqdm/issues/691
[#920]: https://github.com/tqdm/tqdm/issues/920

## [v4.50.1](https://github.com/tqdm/tqdm/releases/tag/v4.50.1) <small><small>(2020-10-07)</small></small>

- 🧯 fix multiprocessing lock creation leak ([#982], [#936], [#759])
  + fixes [#617] which introduced this bug (v4.29.0, released 2019-01-06, undiagnosed until now) where multiple threads could concurrently create and append process locks to a global list, then try to release them without first acquiring :imp:
- ⚡ major test overhaul: fix, update, and speed up
- 🛠 misc CI framework updates
- 🧹 code linting
- 🧹 minor documentation tidy

[#982]: https://github.com/tqdm/tqdm/issues/982
[#936]: https://github.com/tqdm/tqdm/issues/936
[#759]: https://github.com/tqdm/tqdm/issues/759
[#617]: https://github.com/tqdm/tqdm/issues/617

## [v4.50.0](https://github.com/tqdm/tqdm/releases/tag/v4.50.0) <small><small>(2020-09-28)</small></small>

- 🎉 add bar `colour` option ([#1040] <- [#450])
  + for `notebook` as well as `std`/CLI
  + plain text as well as hex (e.g. 'green' or '[#00]ff00')
- 🎉 `notebook` improvements ([#1032] <- [#1031])
  + split bar description into separate widget
  + improve `reset()` (handle width and colour)
- 🧯 fix exceptions when `file` is closed ([#1041], [#1036] <- [#1033])
- 🔍 add & update tests
- 📘 minor documentation updates
- 🔨 move and configure issue/pr templates

[#1040]: https://github.com/tqdm/tqdm/issues/1040
[#450]: https://github.com/tqdm/tqdm/issues/450
[#00]: https://github.com/tqdm/tqdm/issues/00
[#1032]: https://github.com/tqdm/tqdm/issues/1032
[#1031]: https://github.com/tqdm/tqdm/issues/1031
[#1041]: https://github.com/tqdm/tqdm/issues/1041
[#1036]: https://github.com/tqdm/tqdm/issues/1036
[#1033]: https://github.com/tqdm/tqdm/issues/1033

## [v4.49.0](https://github.com/tqdm/tqdm/releases/tag/v4.49.0) <small><small>(2020-09-12)</small></small>

- 🎉 CLI: add `--tee` ([#1014] <- [#1013])
- 🎉 CLI: add `--update` and `--update_to` ([#996] <- [#975])
- 🎉 CLI: add `--null` ([#996])
- 🔨 CLI: accept `-` instead of `_` in options (e.g. `--update-to`)
- 🔨 make `update()` return `True` on `display` to ease efficient use of custom callbacks ([#845])
- 🧯 fix `py>=3` CLI `--delim` encoding error
- 🧯 fix `py>=3.5` version detection in `tqdm.auto` ([#1029] <- [#1028])
- 🧯 fix final ETA when using `initial` ([#1021] <- [#689])
- 📘 update documentation
  + add & update custom callback examples
  + improve help formatting of boolean CLI options
- 🔍 add & update tests

[#1014]: https://github.com/tqdm/tqdm/issues/1014
[#1013]: https://github.com/tqdm/tqdm/issues/1013
[#996]: https://github.com/tqdm/tqdm/issues/996
[#975]: https://github.com/tqdm/tqdm/issues/975
[#996]: https://github.com/tqdm/tqdm/issues/996
[#845]: https://github.com/tqdm/tqdm/issues/845
[#1029]: https://github.com/tqdm/tqdm/issues/1029
[#1028]: https://github.com/tqdm/tqdm/issues/1028
[#1021]: https://github.com/tqdm/tqdm/issues/1021
[#689]: https://github.com/tqdm/tqdm/issues/689

## [v4.48.2](https://github.com/tqdm/tqdm/releases/tag/v4.48.2) <small><small>(2020-08-03)</small></small>

- 🧯 fix `notebook` formatting

## [v4.48.1](https://github.com/tqdm/tqdm/releases/tag/v4.48.1) <small><small>(2020-08-03)</small></small>

- 🧯 fix ANSI escape codes breaking `tqdm.write` ([#692], [#777])
- 🧯 fix long-lived strongref ([#1007], https://bugs.python.org/issue39093)
- 🧯 fix cli `--version` crash on missing `git/refs/heads` ([#635])
- 🧯 fix `contrib.tenumerate` ignoring `total` ([#1017])
- 🧯 fix potential deep => shallow `kwargs` copy issues
- 🎉 improve `notebook` display for unknown `total` ([#1015])
- 🔨 make `asyncio` inherit from `std` rather than `auto`
- 🔨 make `auto` multi-inherit from `autonotebook`, `asyncio` on Python3.5+
- 📘 misc documentation & examples updates
  + mention `docker-compose` requirements ([#771])
- 🧹 misc linting & tidy
- 🛠 misc minor testing framework updates

[#692]: https://github.com/tqdm/tqdm/issues/692
[#777]: https://github.com/tqdm/tqdm/issues/777
[#1007]: https://github.com/tqdm/tqdm/issues/1007
[#635]: https://github.com/tqdm/tqdm/issues/635
[#1017]: https://github.com/tqdm/tqdm/issues/1017
[#1015]: https://github.com/tqdm/tqdm/issues/1015
[#771]: https://github.com/tqdm/tqdm/issues/771

## [v4.48.0](https://github.com/tqdm/tqdm/releases/tag/v4.48.0) <small><small>(2020-07-16)</small></small>

- 🎉 add `tqdm.asyncio` ([#1004], [#772], [#91] <- [#65])
  + supports async iterables (`async for row in tqdm(iterable)`)
  + supports iterables
  + supports `coroutine.send` (`tqdm(coroutine).send`)
  + add `as_completed` wrapper (`for f in tqdm.as_completed(fs)`)
- 🛠 reduce `contrib.discord` logging verbosity
- 🧯 fix potential `pandas()` modifying `**kwargs` bug
- 📘 update documentation
  + add missing inline docstrings
  + update contributing notes
  + update readme
  + add to `examples/` folder
    * async_coroutines
    * coroutine_pipe
  + standardise variable naming
- 🔍 add tests
  + add benchmark tests against popular alternative libraries
  + test new functionality
  + more thorough `miniters` test ([#1003])
- 🛠 misc framework updates
  + tidy changelog helper
  + add helper bots
    * comment-bot `/tag`
    * post-release-bot
      - wiki updater
      - website updater
    * benchmark regressions
      - full/thorough test on schedule & release
      - quick test on PR

[#1004]: https://github.com/tqdm/tqdm/issues/1004
[#772]: https://github.com/tqdm/tqdm/issues/772
[#91]: https://github.com/tqdm/tqdm/issues/91
[#65]: https://github.com/tqdm/tqdm/issues/65
[#1003]: https://github.com/tqdm/tqdm/issues/1003

## [v4.47.0](https://github.com/tqdm/tqdm/releases/tag/v4.47.0) <small><small>(2020-06-28)</small></small>

- 🎉 add `contrib.discord` (similar to `contrib.telegram`) ([#976])
- 🎉 add `contrib.bells` to auto-enable all extras
- 🎉 add `contrib.utils_worker` for common slow tasks (e.g. web I/O)
  + fix lazy large memory usage & discard unsent messages (unprocessed tasks)
- 🧯 fix slow notebook imports ([#955] <- [#709])
- 🧯 fix `gui` `TypeError` on unknown `len()` ([#971])
- 📘 misc documentation/error message updates
  + more succinct ImportError on missing `ipywidgets` ([#872])
  + fix broken/deprecated link ([#981])
  + add inline usage for `contrib.discord` and `contrib.telegram`
- 🛠 misc framework updates
  + add official `py3.8` support ([#986])
  + fix `snap` builds

![contrib.discord](https://img.tqdm.ml/screenshot-discord.png)

![contrib.telegram](https://img.tqdm.ml/screenshot-telegram.gif)

[#976]: https://github.com/tqdm/tqdm/issues/976
[#955]: https://github.com/tqdm/tqdm/issues/955
[#709]: https://github.com/tqdm/tqdm/issues/709
[#971]: https://github.com/tqdm/tqdm/issues/971
[#872]: https://github.com/tqdm/tqdm/issues/872
[#981]: https://github.com/tqdm/tqdm/issues/981
[#986]: https://github.com/tqdm/tqdm/issues/986

## [v4.46.1](https://github.com/tqdm/tqdm/releases/tag/v4.46.1) <small><small>(2020-06-03)</small></small>

- 🧯 fix missing `sys.setcheckinterval` in py3.9 ([#978])
- 🧯 fix `keras.TqdmCallback` compatibility with `tensorflow==2.2.0` ([#979])
- 📘 update documentation
  + correct `contrib.concurrent` correct `max_workers` ([#977])
  + drop prominent mention of `xrange` ([#965])
- 🧹 minor linting

[#978]: https://github.com/tqdm/tqdm/issues/978
[#979]: https://github.com/tqdm/tqdm/issues/979
[#977]: https://github.com/tqdm/tqdm/issues/977
[#965]: https://github.com/tqdm/tqdm/issues/965

## [v4.46.0](https://github.com/tqdm/tqdm/releases/tag/v4.46.0) <small><small>(2020-05-03)</small></small>

- 🎉 add `contrib.telegram` [#949] <- [#948]
- 🎉 add `bash` tab completion and `--comppath` [#946], [#947] <- [#858]
- 🧯 fix exception safety in `external_write_mode` [#940]
- 📘 add `requests` examples ([#242])
- 📘 update documentation

[#949]: https://github.com/tqdm/tqdm/issues/949
[#948]: https://github.com/tqdm/tqdm/issues/948
[#946]: https://github.com/tqdm/tqdm/issues/946
[#947]: https://github.com/tqdm/tqdm/issues/947
[#858]: https://github.com/tqdm/tqdm/issues/858
[#940]: https://github.com/tqdm/tqdm/issues/940
[#242]: https://github.com/tqdm/tqdm/issues/242

## [v4.45.0](https://github.com/tqdm/tqdm/releases/tag/v4.45.0) <small><small>(2020-04-02)</small></small>

- 🔨 propagate and `close()` on exceptions ([#926] <- [#548])
- 🧯 fix nested `clear()`
- ⚒ rework nested `close()` ([#930] <- [#924] <- [#918], [#677])
  + reduces screen flicker/blank space at the cost of ordering
- 📘 update all documentation & demos
- 🔍 add and update tests
- 🛠 dev framework: add pre-commit helper

[#926]: https://github.com/tqdm/tqdm/issues/926
[#548]: https://github.com/tqdm/tqdm/issues/548
[#930]: https://github.com/tqdm/tqdm/issues/930
[#924]: https://github.com/tqdm/tqdm/issues/924
[#918]: https://github.com/tqdm/tqdm/issues/918
[#677]: https://github.com/tqdm/tqdm/issues/677

## [v4.44.1](https://github.com/tqdm/tqdm/releases/tag/v4.44.1) <small><small>(2020-03-29)</small></small>

- 🧯 fix `_utils` `ImportError` => `DeprecationWarning` ([#928] <- [#927])

[#928]: https://github.com/tqdm/tqdm/issues/928
[#927]: https://github.com/tqdm/tqdm/issues/927

## [v4.44.0](https://github.com/tqdm/tqdm/releases/tag/v4.44.0) <small><small>(2020-03-28)</small></small>

- 🎉 add automatic `nrows` and expose for manual override ([#918] -> [#924])
- ⚠️ expose and warn about small `chunksize` in `tqdm.contrib.concurrent.process_map` ([#912])
- 🧯 fix py2 file stream comparison ([#727] -> [#730])
- ⚠️ deprecate `utils._environ_cols_wrapper`
- 🔍 add and update tests
- 📘 add documentation

[#918]: https://github.com/tqdm/tqdm/issues/918
[#924]: https://github.com/tqdm/tqdm/issues/924
[#912]: https://github.com/tqdm/tqdm/issues/912
[#727]: https://github.com/tqdm/tqdm/issues/727
[#730]: https://github.com/tqdm/tqdm/issues/730

## [v4.43.0](https://github.com/tqdm/tqdm/releases/tag/v4.43.0) <small><small>(2020-02-19)</small></small>

- 🧯 fix `notebook` exceptions ([#669] <- [#650])
  + `set_description()` when `disable=True`
- 🔨 `contrib.concurrent`: avoid unnecessary `len(iterable)` ([#893])
- 📘 update documentation
  + clarify etymology ([#895])
  + fix minor typo ([#890])
  + update contributors and years
- 🔍 update tests
- 🧯 fix CI tests for PRs

[#669]: https://github.com/tqdm/tqdm/issues/669
[#650]: https://github.com/tqdm/tqdm/issues/650
[#893]: https://github.com/tqdm/tqdm/issues/893
[#895]: https://github.com/tqdm/tqdm/issues/895
[#890]: https://github.com/tqdm/tqdm/issues/890

## [v4.42.1](https://github.com/tqdm/tqdm/releases/tag/v4.42.1) <small><small>(2020-02-03)</small></small>

- 🎉 support `pandas==1.0.0` ([#780], [#555])
- 📘 minor metadata updates
- 🛠 minor CI test update

[#780]: https://github.com/tqdm/tqdm/issues/780
[#555]: https://github.com/tqdm/tqdm/issues/555

## [v4.42.0](https://github.com/tqdm/tqdm/releases/tag/v4.42.0) <small><small>(2020-01-25)</small></small>

- 🔨 `notebook`: update `disable=None` behaviour ([#880])
- 🎉 `tqdm.keras`: support `tensorflow.keras` as well as `keras` ([#885])
- 🎉 add `contrib` ([#882])
  + `tenumerate` ([#840] <- [#480], [#402])
  + `tzip` <= `zip`
  + `tmap` <= `map`
  + add `concurrent` module
    * `thread_map` <= `concurrent.futures.ThreadPoolExecutor.map`
    * `process_map` <= `concurrent.futures.ProcessPoolExecutor.map`
  + add `itertools` module ([#225]) stub
    * `product`
- 🔍 add & update tests
- 📘 add & update documentation
  + [README](https://github.com/tqdm/tqdm#tqdm)
  + [examples/](https://github.com/tqdm/tqdm/tree/master/examples)
- 🛠 update CI framework

[#880]: https://github.com/tqdm/tqdm/issues/880
[#885]: https://github.com/tqdm/tqdm/issues/885
[#882]: https://github.com/tqdm/tqdm/issues/882
[#840]: https://github.com/tqdm/tqdm/issues/840
[#480]: https://github.com/tqdm/tqdm/issues/480
[#402]: https://github.com/tqdm/tqdm/issues/402
[#225]: https://github.com/tqdm/tqdm/issues/225

## [v4.41.1](https://github.com/tqdm/tqdm/releases/tag/v4.41.1) <small><small>(2020-01-05)</small></small>

- 🧯 `keras` module tidy and fixes
  + fix `batch_size=None` ([#869])
  + add missing `pop('size')`

[#869]: https://github.com/tqdm/tqdm/issues/869

## [v4.41.0](https://github.com/tqdm/tqdm/releases/tag/v4.41.0) <small><small>(2019-12-20)</small></small>

- 🔨 trim on `ncols` overflow with ANSI handling ([#850], [#716] <- [#690])
- 🎉 add `notebook.reset()` ([#864])
- 🎉 add `keras.TqdmCallback` ([#867] <- [#835])
- 📘 documentation updates
  + document newly added features (above)
  + notebook `ncols` percentage/pixels ([#276])
- 🔍 test updates
  + test newly added features (above)
  + add CI for `win` and `osx` ([#841])
  + `py2` threading

[#850]: https://github.com/tqdm/tqdm/issues/850
[#716]: https://github.com/tqdm/tqdm/issues/716
[#690]: https://github.com/tqdm/tqdm/issues/690
[#864]: https://github.com/tqdm/tqdm/issues/864
[#867]: https://github.com/tqdm/tqdm/issues/867
[#835]: https://github.com/tqdm/tqdm/issues/835
[#276]: https://github.com/tqdm/tqdm/issues/276
[#841]: https://github.com/tqdm/tqdm/issues/841

## [v4.40.2](https://github.com/tqdm/tqdm/releases/tag/v4.40.2) <small><small>(2019-12-11)</small></small>

- 🧯 fix `pandas` unhashable func ([#862] -> [#863])
  + add tests

[#862]: https://github.com/tqdm/tqdm/issues/862
[#863]: https://github.com/tqdm/tqdm/issues/863

## [v4.40.1](https://github.com/tqdm/tqdm/releases/tag/v4.40.1) <small><small>(2019-12-11)</small></small>

- 🧯 fix floating point imprecision raising errors ([#859])
- 🧯 fix auto gh releases ([travis-ci/dpl#914](https://github.com/travis-ci/dpl/issues/914))
- 📘 update CONTRIBUTING ([#84 (comment)](https://github.com/tqdm/tqdm/issues/84#issuecomment-167516992))

[#859]: https://github.com/tqdm/tqdm/issues/859
[travis-ci/dpl#914]: https://github.com/travis-ci/dpl/issues/914

## [v4.40.0](https://github.com/tqdm/tqdm/releases/tag/v4.40.0) <small><small>(2019-12-01)</small></small>

- 🎉 officially support `float` for `n` and `total` ([#802])
  + `notebook`: use `FloatProgress` <= `IntProgress` ([#471], [#456])
  + allow imprecision (`n <= total + epsilon`) ([#849])
- 🧯 fix unicode bar format arguments ([#803] -> [#851])
- 🎉 add `contrib` submodule ([#815])
- 🎉 add `wrapattr`, `utils.CallbackIOWrapper`, `contrib.DummyTqdmFile` ([#84] -> [#844])
- 🔍 update tests
- 📘 update documentation
- 🧹 tidy automatic `snap` deployments
- 📘 minor doc update ([#854])

[#802]: https://github.com/tqdm/tqdm/issues/802
[#471]: https://github.com/tqdm/tqdm/issues/471
[#456]: https://github.com/tqdm/tqdm/issues/456
[#849]: https://github.com/tqdm/tqdm/issues/849
[#803]: https://github.com/tqdm/tqdm/issues/803
[#851]: https://github.com/tqdm/tqdm/issues/851
[#815]: https://github.com/tqdm/tqdm/issues/815
[#84]: https://github.com/tqdm/tqdm/issues/84
[#844]: https://github.com/tqdm/tqdm/issues/844
[#854]: https://github.com/tqdm/tqdm/issues/854

## [v4.39.0](https://github.com/tqdm/tqdm/releases/tag/v4.39.0) <small><small>(2019-11-22)</small></small>

- 🎉 add `pandas` builtin operations check ([#843] <- [#697])
- 🔨 avoid unnecessary `dedent` ([#837])
- 🧹 remove unneeded bar logic
- 🧹 misc code tidy
- 📘 update documentation
  + document default argument overriding ([#370])
  + add missing `isatty()` ([#713])
  + update badges
  + add code of conduct
- 🛠 update framework
  + clean CI stages
  + update CI default `py3.6` => `py3.7`
  + automate snap releases ([#686] <- [#685])

[#843]: https://github.com/tqdm/tqdm/issues/843
[#697]: https://github.com/tqdm/tqdm/issues/697
[#837]: https://github.com/tqdm/tqdm/issues/837
[#370]: https://github.com/tqdm/tqdm/issues/370
[#713]: https://github.com/tqdm/tqdm/issues/713
[#686]: https://github.com/tqdm/tqdm/issues/686
[#685]: https://github.com/tqdm/tqdm/issues/685

## [v4.38.0](https://github.com/tqdm/tqdm/releases/tag/v4.38.0) <small><small>(2019-11-09)</small></small>

- 🎉 support `lock_args` for e.g. non-blocking intermediate writes ([#838] -> [#839])
  + use `self.refresh()` in more places
  + add and update performance tests
  + support args for `TqdmDefaultWriteLock.acquire()`
- 🧯 fix colorama on win ([#678], [#764])
- 🛠 framework updates
  + CI cleanup
    * move to stages (check/test/deploy)
    * auto deploy notes
    * deploy only on parent repo
    * separate docker deploy
  + update documentation sync/generation
- 📘 update examples
- 📘 update documentation
- 🔍 add and update tests
- 🧹 misc tidy and linting

[#838]: https://github.com/tqdm/tqdm/issues/838
[#839]: https://github.com/tqdm/tqdm/issues/839
[#678]: https://github.com/tqdm/tqdm/issues/678
[#764]: https://github.com/tqdm/tqdm/issues/764

## [v4.37.0](https://github.com/tqdm/tqdm/releases/tag/v4.37.0) <small><small>(2019-10-31)</small></small>

- 🧯 potential future pandas fix ([#824])
- 🎉 better unicode widechar support ([#803] -> [#410], [#805])
- 🧯 fix example/tqdm_wget unknown total ([#826])
- 🎉 add `stacklevel=2` to warnings ([#821])
- 🛠 misc framework updates
  + snapcraft version fix
  + update issue/pr templates ([#830])
  + update unit tests
- 📘 misc documentation updates
  + update parallel (multiprocessing, ThreadPoolExecutor) example ([#407])
  + add slides, video images
  + add CII Best Practices badge
  + add repology badge
  + update badge icons

[#824]: https://github.com/tqdm/tqdm/issues/824
[#803]: https://github.com/tqdm/tqdm/issues/803
[#410]: https://github.com/tqdm/tqdm/issues/410
[#805]: https://github.com/tqdm/tqdm/issues/805
[#826]: https://github.com/tqdm/tqdm/issues/826
[#821]: https://github.com/tqdm/tqdm/issues/821
[#830]: https://github.com/tqdm/tqdm/issues/830
[#407]: https://github.com/tqdm/tqdm/issues/407

## [v4.36.1](https://github.com/tqdm/tqdm/releases/tag/v4.36.1) <small><small>(2019-09-20)</small></small>

- 🧯 fix CLI entrypoint

## [v4.36.0](https://github.com/tqdm/tqdm/releases/tag/v4.36.0) <small><small>(2019-09-17)</small></small>

- 🎉 expose more custom format params
- 🧯 potential thread safety fix ([#548])
- ⚒ update submodule architecture ([#198] -> [#800])
  + backward-compatibility
  + expose `utils`
  + rename `main` -> `cli`
  + add/fix tests
  + fix minor cached var optimisation
  + `gui` partial upgrade ([#790])
  + `notebook` upgrade ([#790])
    * support `{bar}` in `bar_format` ([#594])
    * inherit methods including `set_*(refresh)` ([#740] -> [#741])
  + ready for `contrib` releases ([#252])
- 🎉 support custom `bar_format` with unknown `total`
- 🧯 fix `tqdm_notebook` red block on explicit `file=None` ([#791])
- 🎉 update notebook to fully support custom `bar_format` ([#594], [#649])
- 🧹 misc tidy
  + warnings
  + linting
  + update submodule contribution guide ([#252])
  + parallel `(py)make test`
  + fix Zenodo metadata
- 📘 update documentation
  + `pandas`, `notebook`, `gui` ([#245])
  + indentation
  + update multiprocessing and multithreading examples ([#796])

[#548]: https://github.com/tqdm/tqdm/issues/548
[#198]: https://github.com/tqdm/tqdm/issues/198
[#800]: https://github.com/tqdm/tqdm/issues/800
[#790]: https://github.com/tqdm/tqdm/issues/790
[#790]: https://github.com/tqdm/tqdm/issues/790
[#594]: https://github.com/tqdm/tqdm/issues/594
[#740]: https://github.com/tqdm/tqdm/issues/740
[#741]: https://github.com/tqdm/tqdm/issues/741
[#252]: https://github.com/tqdm/tqdm/issues/252
[#791]: https://github.com/tqdm/tqdm/issues/791
[#594]: https://github.com/tqdm/tqdm/issues/594
[#649]: https://github.com/tqdm/tqdm/issues/649
[#252]: https://github.com/tqdm/tqdm/issues/252
[#245]: https://github.com/tqdm/tqdm/issues/245
[#796]: https://github.com/tqdm/tqdm/issues/796

## [v4.35.0](https://github.com/tqdm/tqdm/releases/tag/v4.35.0) <small><small>(2019-08-24)</small></small>

- 🎉 add `{bar}` format specifier ([#623] -> [#799])
  + `[width][type]`
- 📘 add tests and documentation
- ⚡ update performance tests

[#623]: https://github.com/tqdm/tqdm/issues/623
[#799]: https://github.com/tqdm/tqdm/issues/799

## [v4.34.0](https://github.com/tqdm/tqdm/releases/tag/v4.34.0) <small><small>(2019-08-18)</small></small>

- 🎉 add `leave=None` convenience option for `leave = position == 0`
- 🔨 ensure nested completed bars respect `leave=True` ([#230])
- 🔨 ensure nested bars are cleared before being moved up ([#795])
- 🎉 support both ` ` and `=` syntax for CLI options ([#761] -> [#774])
- 📘 misc documentation updates ([#778], [#782])
- 🧯 fix/update tests
- 🛠 update GitHub docker package deployment

[#230]: https://github.com/tqdm/tqdm/issues/230
[#795]: https://github.com/tqdm/tqdm/issues/795
[#761]: https://github.com/tqdm/tqdm/issues/761
[#774]: https://github.com/tqdm/tqdm/issues/774
[#778]: https://github.com/tqdm/tqdm/issues/778
[#782]: https://github.com/tqdm/tqdm/issues/782

## [v4.33.0](https://github.com/tqdm/tqdm/releases/tag/v4.33.0) <small><small>(2019-08-08)</small></small>

- 🧯 fix `pandas==0.25` API change ([#780])
- 📘 add contributor badges (`sourcerer`)
- 🧯 fix py26 travis CI
- 🧯 metadata fixes
  + `.zenodo.json`
  + `CODEOWNERS`
- 🛠 GitHub package registry docker deployment
- 🧹 minor linting
- 📘 documentation updates ([#773])

[#780]: https://github.com/tqdm/tqdm/issues/780
[#773]: https://github.com/tqdm/tqdm/issues/773

## [v4.32.2](https://github.com/tqdm/tqdm/releases/tag/v4.32.2) <small><small>(2019-06-18)</small></small>

- 🧯 fix 'Set changed size during iteration' ([#481] -> [#700], [#754])
- 🎉 add `tqdm.autonotebook` check for `$VSCODE_PID` ([#747] -> [#751])
- 🧯 fix missing `multiprocessing` in Jython ([#698])
- 🔨 make `bool(tqdm(iter))` consistent with `bool(iter)` ([#353] -> [#694])
- 🔍 add and update unit tests
- 🛠 add and update documentation & framework
  + update notable contributors list
  + update usage docstrings ([#714], [#715])
  + add funding
  + add `awesome-python` badge
  + trove classifier update
  + update demo notebook badges
  + add JOSS DOI
  + add Zenodo metadata
  + move unnecessary root clutter

[#481]: https://github.com/tqdm/tqdm/issues/481
[#700]: https://github.com/tqdm/tqdm/issues/700
[#754]: https://github.com/tqdm/tqdm/issues/754
[#747]: https://github.com/tqdm/tqdm/issues/747
[#751]: https://github.com/tqdm/tqdm/issues/751
[#698]: https://github.com/tqdm/tqdm/issues/698
[#353]: https://github.com/tqdm/tqdm/issues/353
[#694]: https://github.com/tqdm/tqdm/issues/694
[#714]: https://github.com/tqdm/tqdm/issues/714
[#715]: https://github.com/tqdm/tqdm/issues/715

## [v4.32.1](https://github.com/tqdm/tqdm/releases/tag/v4.32.1) <small><small>(2019-05-13)</small></small>

- 🧯 fix `notebook` with unknown `total` ([#743])

[#743]: https://github.com/tqdm/tqdm/issues/743

## [v4.32.0](https://github.com/tqdm/tqdm/releases/tag/v4.32.0) <small><small>(2019-05-13)</small></small>

- 🎉 support `unit_scale` in `notebook`
- 🎉 support negative update ([#432], [#545])
- 🎉 add `reset()` function ([#547], [#545])
- 🎉 add `[python setup.py] make run`
- 📘 add and update documentation
  - example of dynamic usage ([#735], [#545], [#547], [#432], [#374])
  - note writing issues ([#737])
  - update badges
  - add [PyData2019 slides link](https://tqdm.github.io/PyData2019/slides.html)
  - add [JOSS paper](https://github.com/openjournals/joss-papers/blob/joss.01277/joss.01277/10.21105.joss.01277.pdf)
  - update manpages
  - add docker install
  - add snapcraft install
  - notebooks: add binder, rename RMOTR => notebooks.ai ([#679])
  - prettify and unify contributors/maintainers/authors
- 🛠 CI and release framework updates
  - add snapcraft snaps ([#647])
  - add travis auto-deployment ([#685])
    + PyPI releases
    + docker devel/releases
  - update deployment dev docs
  - fix travis deploy pymake
  - update .gitinore
  - add & update unit tests
  - automate more documentation

[#432]: https://github.com/tqdm/tqdm/issues/432
[#545]: https://github.com/tqdm/tqdm/issues/545
[#547]: https://github.com/tqdm/tqdm/issues/547
[#545]: https://github.com/tqdm/tqdm/issues/545
[#735]: https://github.com/tqdm/tqdm/issues/735
[#545]: https://github.com/tqdm/tqdm/issues/545
[#547]: https://github.com/tqdm/tqdm/issues/547
[#432]: https://github.com/tqdm/tqdm/issues/432
[#374]: https://github.com/tqdm/tqdm/issues/374
[#737]: https://github.com/tqdm/tqdm/issues/737
[#679]: https://github.com/tqdm/tqdm/issues/679
[#647]: https://github.com/tqdm/tqdm/issues/647
[#685]: https://github.com/tqdm/tqdm/issues/685

## [v4.31.1](https://github.com/tqdm/tqdm/releases/tag/v4.31.1) <small><small>(2019-02-10)</small></small>

- 🧯 fix `file.encoding==None` caused by [#598] ([#673] -> [#676])
  + add tests
- 🧹 tidy code, update authors and tests
  + add `setup.py` test to CI

[#598]: https://github.com/tqdm/tqdm/issues/598
[#673]: https://github.com/tqdm/tqdm/issues/673
[#676]: https://github.com/tqdm/tqdm/issues/676

## [v4.31.0](https://github.com/tqdm/tqdm/releases/tag/v4.31.0) <small><small>(2019-02-09)</small></small>

- 🔨 Write bytes to `stdout`/`stderr` in py2 (https://bugs.python.org/issue21363, [#589] -> [#598])
  - Add `write_bytes` parameter for py2/3 default override
- 🎉 support custom bar characters vias `ascii` parameter ([#223] -> [#227])
  - implement, document and test custom bar spinners
- 🎉 support custom `bar_format` with unknown `total` ([#282] -> [#284])
- 🧯 fix `TypeError` when `unit_scale` and unknown `total`
- 📘 document `format_dict`
- 🎉 expose `elapsed_s`, `remaining_s` to `bar_format`
- 🎉 add `unit` option to `bar_format` ([#368])
- 🛠 auto `README.rst` generation framework
  - add notes in `CONTRIBUTING.md`
- 🔍 update tests
- 📘 update documentation
- 🧹 misc code tidy

[#589]: https://github.com/tqdm/tqdm/issues/589
[#598]: https://github.com/tqdm/tqdm/issues/598
[#223]: https://github.com/tqdm/tqdm/issues/223
[#227]: https://github.com/tqdm/tqdm/issues/227
[#282]: https://github.com/tqdm/tqdm/issues/282
[#284]: https://github.com/tqdm/tqdm/issues/284
[#368]: https://github.com/tqdm/tqdm/issues/368

## [v4.30.0](https://github.com/tqdm/tqdm/releases/tag/v4.30.0) <small><small>(2019-01-26)</small></small>

- 🔨 avoid moving when `leave=False`
- 🔍 generalise nested bar tests
- 🎉 add `display()` helper function
- 🎉 add and expose `format_dict` ([#562], [#482], [#494], [#656])
     + allow arbitrary keyword arguments for `format_meter`
     + document `format_dict` overriding
     + add tests for overriding
     + related: [#660] [#172] [#587]
- 🧹 add and tidy developer documentation
- 🧯 fix py3 CLI pipe decoding error ([#663])
- 🛠 framework overhaul (developing, testing, Travis CI updates)
- 🧹 tidy code and style (flake8)
- ⚒ `setup.py` refactor
    + `setup.py make`
        * add support for multi-line commands
        * tidy and efficiency
    + replace `setup.py`'s built-in `make` -> `py-make>=0.1.9` ([#290])
    + add `requirements-dev.txt` and `extras_require[dev]`
- 🧹 add, update and tidy tests
- 📘 include interactive Jupyter demonstration ([#652] -> [#659])
- 📘 update documentation
    + add FAQ about py2 pipes ([#359])
    + add badges
    + update examples
    + update authors

[#562]: https://github.com/tqdm/tqdm/issues/562
[#482]: https://github.com/tqdm/tqdm/issues/482
[#494]: https://github.com/tqdm/tqdm/issues/494
[#656]: https://github.com/tqdm/tqdm/issues/656
[#660]: https://github.com/tqdm/tqdm/issues/660
[#172]: https://github.com/tqdm/tqdm/issues/172
[#587]: https://github.com/tqdm/tqdm/issues/587
[#663]: https://github.com/tqdm/tqdm/issues/663
[#290]: https://github.com/tqdm/tqdm/issues/290
[#652]: https://github.com/tqdm/tqdm/issues/652
[#659]: https://github.com/tqdm/tqdm/issues/659
[#359]: https://github.com/tqdm/tqdm/issues/359

## [v4.29.1](https://github.com/tqdm/tqdm/releases/tag/v4.29.1) <small><small>(2019-01-11)</small></small>

- 🧯 fix `classmethod` lock bug ([#617]: [#457] -> [#658])
- 🔍 add unit test to prevent regression

[#617]: https://github.com/tqdm/tqdm/issues/617
[#457]: https://github.com/tqdm/tqdm/issues/457
[#658]: https://github.com/tqdm/tqdm/issues/658

## [v4.29.0](https://github.com/tqdm/tqdm/releases/tag/v4.29.0) <small><small>(2019-01-06)</small></small>

- 🔨 Avoid global multiprocessing locks ([#611] -> [#617])
- 🎉 Add support for infinite iterables ([#651])
- 🧯 Fix missing attr pos when used in multi-threaded environment ([#573])
- 🔨 Do not join `TMonitor` if it is the current thread ([#613] -> [#641])
- 🎉 Add OpenBSD NIX support ([#638])
- 🧯 Unit tests, general documentation fixes and tidying (e.g. [#642])
- 🛠 CI travis improvements
  + `py37-dev` -> `py37` ([#622])
  + fix `py26`

[#611]: https://github.com/tqdm/tqdm/issues/611
[#617]: https://github.com/tqdm/tqdm/issues/617
[#651]: https://github.com/tqdm/tqdm/issues/651
[#573]: https://github.com/tqdm/tqdm/issues/573
[#613]: https://github.com/tqdm/tqdm/issues/613
[#641]: https://github.com/tqdm/tqdm/issues/641
[#638]: https://github.com/tqdm/tqdm/issues/638
[#642]: https://github.com/tqdm/tqdm/issues/642
[#622]: https://github.com/tqdm/tqdm/issues/622

## [v4.28.1](https://github.com/tqdm/tqdm/releases/tag/v4.28.1) <small><small>(2018-10-21)</small></small>

- 🧯 fix `--manpath` file not found
- 🎉 expose `main():argv`
- 🔍 add unit tests
- 🧹 release framework tidy
  + update .`gitattributes`
  + remove deprecated `make`/`dist` options

## [v4.28.0](https://github.com/tqdm/tqdm/releases/tag/v4.28.0) <small><small>(2018-10-20)</small></small>

- 🧹 remove installation of man pages by default ([#460], [#628])
- 🎉 CLI:add `--manpath` option ([#629])
- 🧯 documentation additions and fixes

[#460]: https://github.com/tqdm/tqdm/issues/460
[#628]: https://github.com/tqdm/tqdm/issues/628
[#629]: https://github.com/tqdm/tqdm/issues/629

## [v4.27.0](https://github.com/tqdm/tqdm/releases/tag/v4.27.0) <small><small>(2018-10-15)</small></small>

- 🧯 fix `str.isnumeric` [#605]
- 🧯 fix `WeakSet` `KeyError` [#548], [#553], [#596] -> [#607]
- 🔨 stop `tqdm_notebook` description truncation [#582] -> [#599]
- 🔨 include `unit_scale` for `rate` [#608]
- 🎉 add `auto` -> nowarning `autonotebook`
- 🎉 add better postfix numeric formatting [#621]
- ⚒ minor refactoring [#609] -> [#616]
- 📘 update documentation
- 🔍 add unit tests
- 🧯 fix py26 CI

[#605]: https://github.com/tqdm/tqdm/issues/605
[#548]: https://github.com/tqdm/tqdm/issues/548
[#553]: https://github.com/tqdm/tqdm/issues/553
[#596]: https://github.com/tqdm/tqdm/issues/596
[#607]: https://github.com/tqdm/tqdm/issues/607
[#582]: https://github.com/tqdm/tqdm/issues/582
[#599]: https://github.com/tqdm/tqdm/issues/599
[#608]: https://github.com/tqdm/tqdm/issues/608
[#621]: https://github.com/tqdm/tqdm/issues/621
[#609]: https://github.com/tqdm/tqdm/issues/609
[#616]: https://github.com/tqdm/tqdm/issues/616

## [v4.26.0](https://github.com/tqdm/tqdm/releases/tag/v4.26.0) <small><small>(2018-09-11)</small></small>

- 🧯 fix `smoothing` ([#566] -> [#601])
- 🔨 `pandas` updates
    + address the `FutureWarning` in `pandas`, drop `pandas` test in py34, add in py37 ([#603])
    + support `pandas` `axis='index' or 'columns'` ([#570])
- 📘 minor documentation updates ([#597], [#600], [#606])
    + developer notes

[#566]: https://github.com/tqdm/tqdm/issues/566
[#601]: https://github.com/tqdm/tqdm/issues/601
[#603]: https://github.com/tqdm/tqdm/issues/603
[#570]: https://github.com/tqdm/tqdm/issues/570
[#597]: https://github.com/tqdm/tqdm/issues/597
[#600]: https://github.com/tqdm/tqdm/issues/600
[#606]: https://github.com/tqdm/tqdm/issues/606

## [v4.25.0](https://github.com/tqdm/tqdm/releases/tag/v4.25.0) <small><small>(2018-08-20)</small></small>

- 🔨 stop monitor on shutdown ([#571], [#572])
- 🧯 fix `find_packages()` for submodules ([#593])
    + properly add `autonotebook` ([#586], 1cf3393)
- 🔨 ignore ANSI escape codes in the bar length calculation ([#450], [#591] -> [#592])
- 📘 update documentation ([#243])

[#571]: https://github.com/tqdm/tqdm/issues/571
[#572]: https://github.com/tqdm/tqdm/issues/572
[#593]: https://github.com/tqdm/tqdm/issues/593
[#586]: https://github.com/tqdm/tqdm/issues/586
[#450]: https://github.com/tqdm/tqdm/issues/450
[#591]: https://github.com/tqdm/tqdm/issues/591
[#592]: https://github.com/tqdm/tqdm/issues/592
[#243]: https://github.com/tqdm/tqdm/issues/243

## [v4.24.0](https://github.com/tqdm/tqdm/releases/tag/v4.24.0) <small><small>(2018-07-26)</small></small>

- 🔨 `autonotebook` submodule for automatic selection of notebook/CLI bar ([#443], [#508])
    + update/add `pandas()` example documentation ([#474])
- 🔨 `NameError:IntProgress` changed to a more helpful `ImportError` ([#187], [#451], [#558])
- 🎉 support `bool()` cast when `disable=True` ([#574])
- 🧯 fix `format_sizeof` hundreds rounding ([#579] -> [#581])
- 📘 ensure URLs in documentation are secure (`https`)

[#443]: https://github.com/tqdm/tqdm/issues/443
[#508]: https://github.com/tqdm/tqdm/issues/508
[#474]: https://github.com/tqdm/tqdm/issues/474
[#187]: https://github.com/tqdm/tqdm/issues/187
[#451]: https://github.com/tqdm/tqdm/issues/451
[#558]: https://github.com/tqdm/tqdm/issues/558
[#574]: https://github.com/tqdm/tqdm/issues/574
[#579]: https://github.com/tqdm/tqdm/issues/579
[#581]: https://github.com/tqdm/tqdm/issues/581

## [v4.23.4](https://github.com/tqdm/tqdm/releases/tag/v4.23.4) <small><small>(2018-05-22)</small></small>

- 🎉 Support pandas 0.23.0 `core.groupby` module layout ([#555] -> [#554])
- 🎉 Add python_requires to help pip ([#557])
- 🛠 minor maintenance updates
  + CI updates: drop travis py33 due to `tox` (tox-dev/tox[#648])
  + minor code tidy

[#555]: https://github.com/tqdm/tqdm/issues/555
[#554]: https://github.com/tqdm/tqdm/issues/554
[#557]: https://github.com/tqdm/tqdm/issues/557
[#648]: https://github.com/tqdm/tqdm/issues/648

## [v4.23.3](https://github.com/tqdm/tqdm/releases/tag/v4.23.3) <small><small>(2018-05-22)</small></small>

- ⚠️ suppress 10 second warning (refix [#323])

[#323]: https://github.com/tqdm/tqdm/issues/323

## [v4.23.2](https://github.com/tqdm/tqdm/releases/tag/v4.23.2) <small><small>(2018-05-02)</small></small>

- 🧯 minor import syntax fix [#496]
- 🧯 re-fix nested overlaps [#477]
- 📘 update documentation and examples
- 🧹 code tidy and abstraction

[#496]: https://github.com/tqdm/tqdm/issues/496
[#477]: https://github.com/tqdm/tqdm/issues/477

## [v4.23.1](https://github.com/tqdm/tqdm/releases/tag/v4.23.1) <small><small>(2018-04-25)</small></small>

- 🧯 fix `AttributeError`s ([#546])
    + `pos`  on initialisation ([#323], [#510] -> [#544])
    + `fp` on `write()` ([#383])
- 🧯 fix py34 CI
- 📘 update documentation

[#546]: https://github.com/tqdm/tqdm/issues/546
[#323]: https://github.com/tqdm/tqdm/issues/323
[#510]: https://github.com/tqdm/tqdm/issues/510
[#544]: https://github.com/tqdm/tqdm/issues/544
[#383]: https://github.com/tqdm/tqdm/issues/383

## [v4.23.0](https://github.com/tqdm/tqdm/releases/tag/v4.23.0) <small><small>(2018-04-15)</small></small>

- 🧯 Fix `disable=True` where`iterable` has no `len()` and is not `None`  ([#539])
- 🎉 Add `ncols` to specify `tqdm_notebook` bar width ([#276] -> [#292])
- 🔨 allow custom `pandas` `total` ([#364] -> [#535])
- 🎉 Add `progress_apply` for `pandas.(Series|DataFrame).(rolling|expanding)` ([#530] -> [#537])
- 🧹 unit tests, pep8 tidy
- 📘 `postfix` non-`dict` documentation note

[#539]: https://github.com/tqdm/tqdm/issues/539
[#276]: https://github.com/tqdm/tqdm/issues/276
[#292]: https://github.com/tqdm/tqdm/issues/292
[#364]: https://github.com/tqdm/tqdm/issues/364
[#535]: https://github.com/tqdm/tqdm/issues/535
[#530]: https://github.com/tqdm/tqdm/issues/530
[#537]: https://github.com/tqdm/tqdm/issues/537

## [v4.22.0](https://github.com/tqdm/tqdm/releases/tag/v4.22.0) <small><small>(2018-04-11)</small></small>

- 🔨 allow direct non-string assignment to `postfix` member (lists, dicts, etc) ([#382] -> [#534])
- 📘 documentation updates
- 🔍 unit tests

[#382]: https://github.com/tqdm/tqdm/issues/382
[#534]: https://github.com/tqdm/tqdm/issues/534

## [v4.21.0](https://github.com/tqdm/tqdm/releases/tag/v4.21.0) <small><small>(2018-04-08)</small></small>

- 🧯 fix [#532] `write()` with manual `position`
  + more robust free position finding
- 🎉 add `TqdmWarning` base class
- 🧯 fix GUI `__del__()`
  + add `TqdmExperimentalWarning`
- 🧯 add, tidy & fix unit tests
- 📘 documentation
  + wiki release notes
  + update contributors
  + fix `7zx` example

[#532]: https://github.com/tqdm/tqdm/issues/532

## [v4.20.0](https://github.com/tqdm/tqdm/releases/tag/v4.20.0) <small><small>(2018-04-03)</small></small>

- 🧹 `pandas` wrapper: remove `*args` and add better `total` handling ([#244], [#299], [#322], [#366] -> [#524])
- 📘 document windows unicode know issues ([#454])
- 🔨 suppress `RuntimeError: Set changed size during iteration` -> `TqdmSynchronisationWarning` ([#481])

[#244]: https://github.com/tqdm/tqdm/issues/244
[#299]: https://github.com/tqdm/tqdm/issues/299
[#322]: https://github.com/tqdm/tqdm/issues/322
[#366]: https://github.com/tqdm/tqdm/issues/366
[#524]: https://github.com/tqdm/tqdm/issues/524
[#454]: https://github.com/tqdm/tqdm/issues/454
[#481]: https://github.com/tqdm/tqdm/issues/481

## [v4.19.9](https://github.com/tqdm/tqdm/releases/tag/v4.19.9) <small><small>(2018-03-27)</small></small>

- 🧯 fix monitor thread termination and update tests ([#527])

[#527]: https://github.com/tqdm/tqdm/issues/527

## [v4.19.8](https://github.com/tqdm/tqdm/releases/tag/v4.19.8) <small><small>(2018-03-27)</small></small>

- 🧯 fix monitoring thread issues
  + avoid uninitialised instance manipulation ([#493])
  + fix thread starting `RuntimeError` ([#522] -> [#523])
- 🔨 these release notes ([#529])

[#493]: https://github.com/tqdm/tqdm/issues/493
[#522]: https://github.com/tqdm/tqdm/issues/522
[#523]: https://github.com/tqdm/tqdm/issues/523
[#529]: https://github.com/tqdm/tqdm/issues/529

## [v4.19.6](https://github.com/tqdm/tqdm/releases/tag/v4.19.6) <small><small>(2018-02-27)</small></small>

- 🎉 CLI improvements
    + `--bytes` implies `--unit B --unit_scale --unit_divisor 1024` ([#503])
    + allow hyphens in CLI arguments ([#511])
- 🧯 synchronisation: fix for `sem_open` on `aarch64` ([#513])
- 🛠 framework update
    + CI/tests, year 2018, py37, badges, documentation

[#503]: https://github.com/tqdm/tqdm/issues/503
[#511]: https://github.com/tqdm/tqdm/issues/511
[#513]: https://github.com/tqdm/tqdm/issues/513

## [v4.19.5](https://github.com/tqdm/tqdm/releases/tag/v4.19.5) <small><small>(2017-12-10)</small></small>

- 🧯 multiprocess/lock fixes ([#457])
- 🔨 `set_description` in notebook ([#345] -> [#475])
- 🧹 minor tidy ([#476])
- 📘 documentation updates

[#457]: https://github.com/tqdm/tqdm/issues/457
[#345]: https://github.com/tqdm/tqdm/issues/345
[#475]: https://github.com/tqdm/tqdm/issues/475
[#476]: https://github.com/tqdm/tqdm/issues/476

## [v4.19.4](https://github.com/tqdm/tqdm/releases/tag/v4.19.4) <small><small>(2017-10-15)</small></small>

- 🧯 fix `Lock:NotImplementedError` on certain systems ([#466] -> [#468])
- 🔨 use recursive locks ([#469] -> [#468])
    - fix deadlocks
- 🧹 tidy ([#448])
- 🔨 `flush()` on `moveto()` ([#398] -> [#399], [#420], [#467])
- 🔍 update tests and benchmarks

[#466]: https://github.com/tqdm/tqdm/issues/466
[#468]: https://github.com/tqdm/tqdm/issues/468
[#469]: https://github.com/tqdm/tqdm/issues/469
[#468]: https://github.com/tqdm/tqdm/issues/468
[#448]: https://github.com/tqdm/tqdm/issues/448
[#398]: https://github.com/tqdm/tqdm/issues/398
[#399]: https://github.com/tqdm/tqdm/issues/399
[#420]: https://github.com/tqdm/tqdm/issues/420
[#467]: https://github.com/tqdm/tqdm/issues/467

## [v4.19.2](https://github.com/tqdm/tqdm/releases/tag/v4.19.2) <small><small>(2017-10-08)</small></small>

- 🔨 `flush()` on `refresh()` ([#459] from [#317])
- 🔨 status printer updates ([#331])
    + use `sp()` in `refresh()`
    + remove redundant `clear():nomove=False`
- 📘 misc minor documentation updates
- 🔍 unit tests

[#459]: https://github.com/tqdm/tqdm/issues/459
[#317]: https://github.com/tqdm/tqdm/issues/317
[#331]: https://github.com/tqdm/tqdm/issues/331

## [v4.19.1](https://github.com/tqdm/tqdm/releases/tag/v4.19.1) <small><small>(2017-10-03)</small></small>

- 🔨 `rate_(no)inv(_fmt)` ([#72], b228bc3)
- 🧹 `__repr__()` tidy ([#389])
- 🧯 fix `write()` before initialisation `AttributeError: _lock` ([#457])
- 📘 `man` pages
- 📘 documentation updates

[#72]: https://github.com/tqdm/tqdm/issues/72
[#389]: https://github.com/tqdm/tqdm/issues/389
[#457]: https://github.com/tqdm/tqdm/issues/457

## [v4.18.0](https://github.com/tqdm/tqdm/releases/tag/v4.18.0) <small><small>(2017-09-30)</small></small>

- ⛑ Thread safety! ([#285] -> [#291] -> [#329], [#407], [#417])
- 🔨 Ease redirection of `sys.stdout`/`stderr` ([#422])
- 🧯 Minor internal stream bugfix ([#439])
- 🧯 `AttributeError` fixes ([#323], [#324], [#418])

Related to:

- 🔨 Misc bugs ([#334])
- 🔨 `concurrent.futures` ([#97])
- 🔨 Multi-`tqdm` ([#143])
- 🔨 `flush()` and `refresh()` ([#331])
- 🔨 Newline on `refresh()` ([#361])
- 🔨 Nested trees ([#384])
- 🔨 Manually positioned nested bars clearing ([#385])

[#285]: https://github.com/tqdm/tqdm/issues/285
[#291]: https://github.com/tqdm/tqdm/issues/291
[#329]: https://github.com/tqdm/tqdm/issues/329
[#407]: https://github.com/tqdm/tqdm/issues/407
[#417]: https://github.com/tqdm/tqdm/issues/417
[#422]: https://github.com/tqdm/tqdm/issues/422
[#439]: https://github.com/tqdm/tqdm/issues/439
[#323]: https://github.com/tqdm/tqdm/issues/323
[#324]: https://github.com/tqdm/tqdm/issues/324
[#418]: https://github.com/tqdm/tqdm/issues/418
[#334]: https://github.com/tqdm/tqdm/issues/334
[#97]: https://github.com/tqdm/tqdm/issues/97
[#143]: https://github.com/tqdm/tqdm/issues/143
[#331]: https://github.com/tqdm/tqdm/issues/331
[#361]: https://github.com/tqdm/tqdm/issues/361
[#384]: https://github.com/tqdm/tqdm/issues/384
[#385]: https://github.com/tqdm/tqdm/issues/385

## [v4.17.1](https://github.com/tqdm/tqdm/releases/tag/v4.17.1) <small><small>(2017-09-26)</small></small>

- 🔨 initialise `n` even when disabled ([#438])
- 🎉 better unicode detection ([#437])
- 🧯 `__repr__()` bugfix ([#441])

[#438]: https://github.com/tqdm/tqdm/issues/438
[#437]: https://github.com/tqdm/tqdm/issues/437
[#441]: https://github.com/tqdm/tqdm/issues/441

## [v4.17.0](https://github.com/tqdm/tqdm/releases/tag/v4.17.0) <small><small>(2017-09-20)</small></small>

- 🔨 easier redirect of `stdout` ([#426] -> [#431])
    - `cls.external_write_mode() @contextmanager`
- 🔨 `refresh=True` for `set_description`/`update`(`_str`) ([#317] -> [#377])

[#426]: https://github.com/tqdm/tqdm/issues/426
[#431]: https://github.com/tqdm/tqdm/issues/431
[#317]: https://github.com/tqdm/tqdm/issues/317
[#377]: https://github.com/tqdm/tqdm/issues/377

## [v4.16.0](https://github.com/tqdm/tqdm/releases/tag/v4.16.0) <small><small>(2017-09-20)</small></small>

- 🔨 more formatting control ([#347] -> [#362])
    - `set_postfix_str()`, `set_description_str()`
    - move `": "` to `bar_format`
    - complements [#266], [#270]
- 🎉 better CLI support (e.g. hyphenated paths) ([#421] [#423] -> [#424])
- 🔍 more unit tests ([#411])
    - upgrade to pypy2/3-5.8.0
    - add py37-dev
- 📘 doc updates

[#347]: https://github.com/tqdm/tqdm/issues/347
[#362]: https://github.com/tqdm/tqdm/issues/362
[#266]: https://github.com/tqdm/tqdm/issues/266
[#270]: https://github.com/tqdm/tqdm/issues/270
[#421]: https://github.com/tqdm/tqdm/issues/421
[#423]: https://github.com/tqdm/tqdm/issues/423
[#424]: https://github.com/tqdm/tqdm/issues/424
[#411]: https://github.com/tqdm/tqdm/issues/411

## [v4.15.0](https://github.com/tqdm/tqdm/releases/tag/v4.15.0) <small><small>(2017-07-29)</small></small>

- 🧯 minor fixes ([#395])
- 📘 minor documentation updates ([#400], [#401], [#412])
- 🎉 better `pandas` support ([#351] -> [#409])
- 🧯 Jupyter notebook fix ([#352], [#369] -> [#373], [#405])
- ⚡ optimise `setcheckinterval`/`setswitchinterval` ([#376])
- 🎉 add `unit_scale` ([#273], [#295] -> [#378])

[#395]: https://github.com/tqdm/tqdm/issues/395
[#400]: https://github.com/tqdm/tqdm/issues/400
[#401]: https://github.com/tqdm/tqdm/issues/401
[#412]: https://github.com/tqdm/tqdm/issues/412
[#351]: https://github.com/tqdm/tqdm/issues/351
[#409]: https://github.com/tqdm/tqdm/issues/409
[#352]: https://github.com/tqdm/tqdm/issues/352
[#369]: https://github.com/tqdm/tqdm/issues/369
[#373]: https://github.com/tqdm/tqdm/issues/373
[#405]: https://github.com/tqdm/tqdm/issues/405
[#376]: https://github.com/tqdm/tqdm/issues/376
[#273]: https://github.com/tqdm/tqdm/issues/273
[#295]: https://github.com/tqdm/tqdm/issues/295
[#378]: https://github.com/tqdm/tqdm/issues/378

## [v4.14.0](https://github.com/tqdm/tqdm/releases/tag/v4.14.0) <small><small>(2017-07-29)</small></small>

- 🎉 add `unit_divisor` [#354] -> [#356] 
- 📘 update examples

[#354]: https://github.com/tqdm/tqdm/issues/354
[#356]: https://github.com/tqdm/tqdm/issues/356

## [v4.13.0](https://github.com/tqdm/tqdm/releases/tag/v4.13.0) <small><small>(2017-05-29)</small></small>

- 🎉 support unknown systems [warner/magic-wormhole#158], [#76], [#344] -> [#390]
- 🎉 support nested/multi-bars better [#384], [#285], [#329] -> [#385]
- 🔨 ease redirection of output (default: `sys.stderr` -> `None`) [xonsh/xonsh#2058], [#329], [#275] -> [#293]
    + add [examples/redirect_print.py](https://github.com/tqdm/tqdm/blob/master/examples/redirect_print.py)
- 📘 minor documentation updates

[warner/magic-wormhole#158]: https://github.com/warner/magic-wormhole/issues/158
[#76]: https://github.com/tqdm/tqdm/issues/76
[#344]: https://github.com/tqdm/tqdm/issues/344
[#390]: https://github.com/tqdm/tqdm/issues/390
[#384]: https://github.com/tqdm/tqdm/issues/384
[#285]: https://github.com/tqdm/tqdm/issues/285
[#329]: https://github.com/tqdm/tqdm/issues/329
[#385]: https://github.com/tqdm/tqdm/issues/385
[xonsh/xonsh#2058]: https://github.com/xonsh/xonsh/issues/2058
[#329]: https://github.com/tqdm/tqdm/issues/329
[#275]: https://github.com/tqdm/tqdm/issues/275
[#293]: https://github.com/tqdm/tqdm/issues/293

## [v4.12.0](https://github.com/tqdm/tqdm/releases/tag/v4.12.0) <small><small>(2017-05-29)</small></small>

- 🧯 fix monitor race condition [#338] -> [#339]
- 🎉 add explicit NetBSD support [#344]
- 🧹 documentation tidy

[#338]: https://github.com/tqdm/tqdm/issues/338
[#339]: https://github.com/tqdm/tqdm/issues/339
[#344]: https://github.com/tqdm/tqdm/issues/344

## [v4.11.2](https://github.com/tqdm/tqdm/releases/tag/v4.11.2) <small><small>(2017-01-24)</small></small>

- ⛑ thread safety [#332]
- 🔨 address `DeprecationWarning` [#319] -> [#326]
- 🔨 version extra [#328] -> [#330]
  - security fix ([CVE-2016-10075](https://nvd.nist.gov/vuln/detail/CVE-2016-10075))
  - add non-master branch name
- ⛑ minor safety
- 📘 minor documentation and comments

[#332]: https://github.com/tqdm/tqdm/issues/332
[#319]: https://github.com/tqdm/tqdm/issues/319
[#326]: https://github.com/tqdm/tqdm/issues/326
[#328]: https://github.com/tqdm/tqdm/issues/328
[#330]: https://github.com/tqdm/tqdm/issues/330

## [v4.11.1](https://github.com/tqdm/tqdm/releases/tag/v4.11.1) <small><small>(2017-01-23)</small></small>

Officially support Python 3.6, addressing [#333]

[#333]: https://github.com/tqdm/tqdm/issues/333

## [v4.11.0](https://github.com/tqdm/tqdm/releases/tag/v4.11.0) <small><small>(2017-01-12)</small></small>

- 🎉 `postfix` argument added [#266]->[#270] 
- 🧯 fix tests for
  - `numpy` [#272]->[#302]
  - `PyPy3` [#318]->[#325]
- 📘 `7z` extraction example script
- 📘 new logo [#315] 
- 📘 hit counter with logo colours and stats
- 📘 documentation updates
- ⛑ safer `setup.py` `Makefile` emulation
- 📘 better github contributions integrations and Code of Conduct [#310]

[#266]: https://github.com/tqdm/tqdm/issues/266
[#270]: https://github.com/tqdm/tqdm/issues/270
[#272]: https://github.com/tqdm/tqdm/issues/272
[#302]: https://github.com/tqdm/tqdm/issues/302
[#318]: https://github.com/tqdm/tqdm/issues/318
[#325]: https://github.com/tqdm/tqdm/issues/325
[#315]: https://github.com/tqdm/tqdm/issues/315
[#310]: https://github.com/tqdm/tqdm/issues/310

## [v4.10.0](https://github.com/tqdm/tqdm/releases/tag/v4.10.0) <small><small>(2016-11-12)</small></small>

- 🧯 fix maxinterval to adjust miniters to mininterval [#249]
- 🧯 minor bugfixes (eg [#288])
- ⚡ misc optimisations, unit tests, and benchmarks (eg [#298])
- 📘 documentation updates

[#249]: https://github.com/tqdm/tqdm/issues/249
[#288]: https://github.com/tqdm/tqdm/issues/288
[#298]: https://github.com/tqdm/tqdm/issues/298

## [v4.9.0](https://github.com/tqdm/tqdm/releases/tag/v4.9.0) <small><small>(2016-10-31)</small></small>

- 🔨 monitoring thread to automatically to adjust `miniters` and avoid exceeding `maxinterval`
  - test race conditions
  - kill on KeyboardInterrupt + instant refresh
  - low performance overhead, option to disable
- 🎉 new CLI argument: `--bytes` to count chars
- 🔨 disable automatically on non-TTY ([#281])
- 🧯 fixed `refresh()` and `clear()` if disabled ([#286])
- 🧯 misc fixes
- 📘 documentation
- 🔍 unit tests
- ⚡ optimisations, style fixes
- 📘 codacy badge
- ⚠️ safety and warning suppression
- 🔨 ignore coverall failures ([#283])
- 🧯 fix broken link in README ([#262])
- ⚡ Fix `time()` in `refresh()` + avoid `write()` races ([#264])
- 🧯 Fix `__repr__()` [#269]
- 🧯 Fix `update(0)` causing `ZeroDivisionError` (on first call) [#268]
- 🔍 Faster simple bar for perf test ([#257])
- 🔨 cleaner `tqdm_notebook` exit when not run in a notebook ([#267])
- 🔨 Disable coveralls because of duplicate comments on github ([#263])
- 🔨 Migrate codecov config -> codecov.yml

[#281]: https://github.com/tqdm/tqdm/issues/281
[#286]: https://github.com/tqdm/tqdm/issues/286
[#283]: https://github.com/tqdm/tqdm/issues/283
[#262]: https://github.com/tqdm/tqdm/issues/262
[#264]: https://github.com/tqdm/tqdm/issues/264
[#269]: https://github.com/tqdm/tqdm/issues/269
[#268]: https://github.com/tqdm/tqdm/issues/268
[#257]: https://github.com/tqdm/tqdm/issues/257
[#267]: https://github.com/tqdm/tqdm/issues/267
[#263]: https://github.com/tqdm/tqdm/issues/263

## [v4.8.4](https://github.com/tqdm/tqdm/releases/tag/v4.8.4) <small><small>(2016-08-17)</small></small>

- ⚡ 14% overhead reduction
- 🧯 fix exception when closing `tqdm_notebook` without a `total`
- 🎉 support more pandas modules
  - pandas.Series.progress_map
  - pandas.DataFrame.progress_applymap
  - Panel.progress_apply
  - PanelGroupBy.progress_apply
  - GroupBy.progress_aggregate
  - GroupBy.progress_transform
- 🛠 faster CI builds
- 📘 misc documentation update and link to wiki

## [v4.8.1](https://github.com/tqdm/tqdm/releases/tag/v4.8.1) <small><small>(2016-07-25)</small></small>

- ⚠️ custom tqdm warning/exceptions
- 🔍 tests now multiprocessed and include pandas

## [v4.8.0](https://github.com/tqdm/tqdm/releases/tag/v4.8.0) <small><small>(2016-07-25)</small></small>

- ⚠️ `tqdm.pandas` classmethod replaces `tqdm_pandas` function (deprecated)
- 🧯 `ipython` aliased imports fixes
- 🔨 `write` without any instances
- 📘 readme update
- 📘 examples update
- 🧯 test fixes and updates

## [v4.7.6](https://github.com/tqdm/tqdm/releases/tag/v4.7.6) <small><small>(2016-06-30)</small></small>

- 🎉 support for pandas series
- 🎉 support for numpy arrays
- 🧹 tidy & coverage

## [v4.7.4](https://github.com/tqdm/tqdm/releases/tag/v4.7.4) <small><small>(2016-06-04)</small></small>

- 🎉 `pandas.DataFrame.apply` support
- 🔨 `tqdm_notebook.write()`
- 🔨 `tqdm_gui.write()`
- 🧯 misc notebook fixes
- ⚡ delay notebook imports (>80% reduction in import time when unused)
- 🔨 optional `colorama` only on windows
- 🧹 documentation tidy
- 🔍 more & faster tests

## [v4.7.0](https://github.com/tqdm/tqdm/releases/tag/v4.7.0) <small><small>(2016-05-15)</small></small>

- 🎉 CLI custom delimiter support
- 🔨 More robust CLI argument parsing
  - either one or two `-` preceding kwargs (eg `-ascii` or `--ascii`)
  - no positional args (so no need to quote multi-word `-desc` for example)
  - `bool` kwargs with implicit value=`True` still supported
  - optional `=` sign after kwargs
- 🔍 tests
- 📘 doc updates, badges
  - pyversions, doi, licence, github

## [v4.6.2](https://github.com/tqdm/tqdm/releases/tag/v4.6.2) <small><small>(2016-05-15)</small></small>

- 🧯 Fix warnings due to IPython/Jupyter widget

## [v4.6.1](https://github.com/tqdm/tqdm/releases/tag/v4.6.1) <small><small>(2016-05-15)</small></small>

- 🎉 add IPython/Jupyter support
- 🧯 fix `{bar}` length breaking display when using custom `bar_format`
- 🎉 add a no inversion rate formatting for `bar_format` (i.e., always show `it/s` and never `s/it`)

## [v4.5.0](https://github.com/tqdm/tqdm/releases/tag/v4.5.0) <small><small>(2016-04-25)</small></small>

- 🔨 print messages within (nested) loops using `tqdm.write(...)`

## [v4.4.3](https://github.com/tqdm/tqdm/releases/tag/v4.4.3) <small><small>(2016-04-24)</small></small>

- 🧹 remove `docopt` dependency for CLI
- 🎉 re-added `update(0)` ability to trigger refresh
- 🧯 minor fixes
  - re-added (OSI approved) licence to source
  - dev versioning auto-fallback
- ⚡ slight speed optimisation
- 🔍 tests
- 📘 documentation

## [v4.4.1](https://github.com/tqdm/tqdm/releases/tag/v4.4.1) <small><small>(2016-04-22)</small></small>

- 🔨 Module execution in CLI pipes!
  - `tqdm` executable
  - documentation
  - tests
- 🔨 MSYS aded to supported envs
- 🎉 better VTE support
- 🔨 dev versioning
- 🔍 tests

## [v4.2.0](https://github.com/tqdm/tqdm/releases/tag/v4.2.0) <small><small>(2016-04-22)</small></small>

- 📘 MPL licence!
- 📘 slightly updated logo
- 📘 update examples
- 🔨 `update(0)` allowed
- 🎉 better VTE support
  - ascii fallback when unicode not available

## [v4.0.0](https://github.com/tqdm/tqdm/releases/tag/v4.0.0) <small><small>(2016-02-04)</small></small>

- 🔨 automate `nested`
  - deprecate `nested`
  - add manual override control with `position`
- 📘 documentation and example updates, coverage and tests
- 🔨 make `leave==True` by default (was `False`)

## [v3.8.0](https://github.com/tqdm/tqdm/releases/tag/v3.8.0) <small><small>(2016-01-31)</small></small>

- 🔨 update(n<1) raises error
- 📘 sanitise and update examples and README
- 🧯 fix setup.py encoding error
- 🧹 remove py32 from Travis
- 📘 changelog more accessible from README

## [v3.7.1](https://github.com/tqdm/tqdm/releases/tag/v3.7.1) <small><small>(2016-01-13)</small></small>

- 🎉 Added more OS support (FreeBSD, Solaris/SunOS)
- 🔍 Added Python3.5 support and tests
- 🎉 Added IronPython2.7 support
- 🧯 Fix Makefile management for Python3
- 🔍 Added relative timing for tests
- 🔨 More stable smoothed ETA
- ⚒ Refactoring _everything_ into one big `tqdm` class for even more subclassing fun

## [v3.6.0](https://github.com/tqdm/tqdm/releases/tag/v3.6.0) <small><small>(2015-12-31)</small></small>

Added support for "restarting" a progressbar after a long pause without making the iteration rate go haywire. Simply call the `unpause()` method on the `tqdm` instance that is about to be restarted. Can also start `tqdm` skipping a number of steps specified by `initial` (without bias-ing ETA).

## [v3.5.0](https://github.com/tqdm/tqdm/releases/tag/v3.5.0) <small><small>(2015-12-31)</small></small>

- 🔨 Fully customisable output format using the `bar_format` keyword argument.
  - Valid strings: bar, n, n_fmt, total, total_fmt, percentage, rate, rate_fmt, elapsed, remaining, l_bar, r_bar, desc
  - Example: `bar_format='{desc}{bar}{rate:03.3d}'`
  - Default: '{l_bar}{bar}{r_bar}', where l_bar is '{desc}{percentage:3.0f}%|' and r_bar is '| {n_fmt}/{total_fmt} [{elapsed_str}<{remaining_str}, {rate_fmt}]'.
- 🎉 Solaris, FreeBSD support mentioned
- 🔨 Link redirects circumvented

## [v3.3.0](https://github.com/tqdm/tqdm/releases/tag/v3.3.0) <small><small>(2015-12-31)</small></small>

- 🎉 Support added for pandas `apply` => `progress_apply`
- 🔨 80-char width when running interactive `help()`
- 📘 update examples using `with` syntax

## [v3.1.4](https://github.com/tqdm/tqdm/releases/tag/v3.1.4) <small><small>(2015-11-28)</small></small>

Added `smoothing` and `maxinterval` features for smooth progress bar and rate for unconstant, variable changes in update times, and abstracted gui to its own class and file.

Also added a performance test to prevent performance regressions.

## [v2.2.4](https://github.com/tqdm/tqdm/releases/tag/v2.2.4) <small><small>(2015-11-08)</small></small>

Added the dynamic management of the bar on window resize, plus a better internal testing/build workflow using `python setup.py make [alias]`.

## [v2.0.0](https://github.com/tqdm/tqdm/releases/tag/v2.0.0) <small><small>(2015-10-11)</small></small>

First public release of the next generation of tqdm, with lots of new features, more speed, more unit testing, more coverage (100% yeah!), more beer and coffee.

This release can also be downloaded on [PyPi here](https://pypi.python.org/pypi/tqdm/2.0.0).
