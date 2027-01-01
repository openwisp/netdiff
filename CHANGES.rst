Changelog
=========

Version 1.4.0 [unreleased]
--------------------------

Work in progress.

Version 1.3.2 [2026-12-30]
--------------------------

Bugfixes
~~~~~~~~

- Preserved causes of topology retrieval and parsing errors `#196
  <https://github.com/openwisp/netdiff/issues/196>`_

  Report invalid UTF-8 HTTP responses and the reported malformed NetJSON
  node data as netdiff exceptions. Include enough detail in the messages
  for applications to show them directly, and explicitly chain the
  original exceptions when translating errors for callers.

Version 1.3.1 [2026-10-21]
--------------------------

Changes
~~~~~~~

Other changes
+++++++++++++

- Dropped Python 3.10 (EOL, security risks).

Dependencies
++++++++++++

- Bumped ``telnetlib3<6``.

  Updates the requirements on `telnetlib3
  <https://github.com/jquast/telnetlib3>`__ to permit the latest version.
  - `Release notes <https://github.com/jquast/telnetlib3/releases>`__ -
  `Changelog
  <https://github.com/jquast/telnetlib3/blob/master/docs/history.rst>`__ -
  `Commits <https://github.com/jquast/telnetlib3/compare/5.0.0...5.0.1>`__

- Replaced `openvpn-status <https://github.com/tonyseek/openvpn-status>`_
  with `openvpn-status-reader
  <https://github.com/openwisp/openvpn-status-reader>`_.

Version 1.3.0 [2026-09-01]
--------------------------

Changes
~~~~~~~

Dependencies
++++++++++++

- Bumped ``openvpn-status`` from ``>=0.2,<0.3`` to `>=0.2.2,<0.3
  <https://openvpn-status.readthedocs.io/en/latest/changes.html>`_.
- Bumped ``networkx`` from ``>=2.6,<3.5`` to `>=3.4,<3.7
  <https://networkx.org/documentation/stable/release/release_3.6.html>`_.
- `Replaced Exscript with telnetlib3
  <https://github.com/openwisp/netdiff/issues/166>`_, changing the
  requirement from ``Exscript>=2.6.32`` to `telnetlib3>=5,<6
  <https://github.com/jquast/telnetlib3/releases/tag/5.0.0>`_.

Version 1.2.0 [2025-10-24]
--------------------------

Changes
~~~~~~~

Dependencies
++++++++++++

- Bumped ``networkx>=2.6,<3.5``.
- Added support for Python ``3.11``, ``3.12``, and ``3.13``.
- Dropped support for Python ``3.8``.

Version 1.1.0 [14-08-2024]
--------------------------

Features
~~~~~~~~

- Added parser for WireGuard
- Added parser for ZeroTier

Changes
~~~~~~~

**Dependencies:**

- Bumped ``networkx>=2.6,<3.4``
- Added support for Python ``3.10``
- Dropped support for Python ``3.7``

Version 1.0.0 [28-04-2022]
--------------------------

- [deps] Updated dependencies and dependency monitoring badge
- [change] Added compatibility for latest OLSRd1 jsoninfo format

Version 0.9.0 [28-07-2020]
--------------------------

- **Backward incompatible change for OpenVPN Parser**: switched to use
  common name as netjson ID to avoid duplicate nodes when multiple nodes
  are behind the same public IP, for more information see `Specialized
  features: OpenVPN <https://github.com/openwisp/netdiff#openvpn>`_

Version 0.8.0 [28-06-2020]
--------------------------

- Fix: fixed parsing issue in OpenVPN which caused some node and links to
  be missed if the OpenVPN nodes had same IP but different ports
- Feature: detect changes in nodes and links
- Change: Added/remove/changed nodes/links are now sorted
- Change: Unspecified fields like node's label and link's ``cost_text``
  are now always shown as empty string if they are not specified
- Change: Parse ``cost_text`` field from links
- **Backward incompatible change**: the output of ``diff`` in this release
  differs slightly from the previous versions. Applications using previous
  netdiff versions will likely need minor adjustments to their code
- Documentation Improvements
- Added support for openwisp-utils~=0.5.0

Version 0.7.0 [15-01-2020]
--------------------------

- Dropped support for python 2

Version 0.6.1 [10-01-2019]
--------------------------

- Added ``DiGraph`` support for NetJsonParser
- Updated networkx version
- [openvpn] Ignore UNDEF nodes

Version 0.6.0 [27-12-2017]
--------------------------

- `2283d6d <https://github.com/ninuxorg/netdiff/commit/2283d6d>`_:
  [openvpn] Convert node properties to integer
- `6b72dab <https://github.com/ninuxorg/netdiff/commit/6b72dab>`_:
  [openvpn] Avoid failing if data is empty
- `#56 <https://github.com/ninuxorg/netdiff/pull/56>`_: Updated networkx
  to 2.0

Version 0.5.2 [26-12-2017]
--------------------------

- `#55 <https://github.com/ninuxorg/netdiff/pull/55>`_: Added a label in
  OpenvpnParser output
- `#52 <https://github.com/ninuxorg/netdiff/pull/52>`_: Added a label in
  NetjsonParser output
- `#49 <https://github.com/ninuxorg/netdiff/pull/49>`_: Added support to
  TAP mode in OpenVPN parser

Version 0.5.1 [29-09-2017]
--------------------------

- `#47 <https://github.com/ninuxorg/netdiff/pull/47>`_: Added OpenVPN
  parser

Version 0.5.0 [30-08-2017]
--------------------------

- `#40 <https://github.com/ninuxorg/netdiff/issues/40>`_: implemented
  stricter input (**backward incompatible**)

Version 0.4.8 [30-08-2017]
--------------------------

- pinned precise supported versions of dependencies to avoid
  incompatibilities

Version 0.4.7 [04-01-2016]
--------------------------

- `c79b745 <https://github.com/ninuxorg/netdiff/commit/c79b745>`_: fixed
  return value of ``_get_primary_address()`` in ``BatmanParser``

Version 0.4.6 [27-12-2015]
--------------------------

- `#36 <https://github.com/ninuxorg/netdiff/issues/36>`_: fixed wrong diff
  when same nodes but different links

Version 0.4.5 [28-09-2015]
--------------------------

- `#34 <https://github.com/ninuxorg/netdiff/issues/34>`_: show
  ``local_addresses`` in NetJSON output (``OlsrParser``, ``BatmanParser``
  and ``NetJsonParser``)
- `#29 <https://github.com/ninuxorg/netdiff/issues/29>`_: support
  additional properties in NetJSON output
- `#32 <https://github.com/ninuxorg/netdiff/issues/32>`_: mock telnet
  requests in tests
- `63a5e8a <https://github.com/ninuxorg/netdiff/commit/63a5e8a>`_: added
  ``"Unrecognized format"`` message in ``ParserError`` exceptions
- `9ed48a4 <https://github.com/ninuxorg/netdiff/commit/9ed48a4>`_: added
  arbitrary metric value (average of tx and rx) in ``Bmx6Parser``

Version 0.4.4 [06-09-2015]
--------------------------

- `#31 <https://github.com/ninuxorg/netdiff/issues/31>`_: mocked HTTP
  requests in tests
- `#28 <https://github.com/ninuxorg/netdiff/issues/28>`_: replaced weight
  with cost in all NetJSON occurrences

Version 0.4.3 [02-07-2015]
--------------------------

- `#27 <https://github.com/ninuxorg/netdiff/issues/27>`_: added support
  for txtinfo format to ``BatmanParser``
- `ab9c40 <https://github.com/ninuxorg/netdiff/commit/ab9c40>`_, `9ac89a
  <https://github.com/ninuxorg/netdiff/commit/9ac89a>`_: minor
  optimizations and simplifications in ``BatmanParser``
- `990a30 <https://github.com/ninuxorg/netdiff/commit/990a30>`_: minor
  optimization in ``Bmx6Parser``
- `64f8f44 <https://github.com/ninuxorg/netdiff/commit/64f8f44>`_: the
  parse() method of each parser now must return a networkx.Graph instance
  instead of storing it

Version 0.4.2 [27-06-2015]
--------------------------

- `deea34 <https://github.com/ninuxorg/netdiff/commit/deea34>`_: skip
  links with infinite cost in ``OlsrParser``

Version 0.4.1 [26-06-2015]
--------------------------

- `#13 <https://github.com/ninuxorg/netdiff/issues/13>`_: added support
  for OLSR 0.6.x txtinfo plugin
- `e94e91 <https://github.com/ninuxorg/netdiff/commit/e94e91>`_: updated
  default "version" attribute of ``OlsrParser``

Version 0.4 [14-06-2015]
------------------------

- `#21 <https://github.com/ninuxorg/netdiff/issues/21>`_: **breaking
  change** made ``diff`` output consistent with NetJSON ``NetworkGraph``
- `#24 <https://github.com/ninuxorg/netdiff/issues/24>`_: add "changed"
  section to ``diff`` to show changes in weight
- `a6a161a <https://github.com/ninuxorg/netdiff/commit/a6a161a>`_:
  ``diff`` now returns an OrderedDict

Version 0.3.2 [03-06-2015]
--------------------------

- `#26 <https://github.com/ninuxorg/netdiff/issues/26>`_: renamed
  exceptions with "NetParser" prefix
- `#25 <https://github.com/ninuxorg/netdiff/issues/25>`_: raise Exception
  if topology file/URL not reachable
- `53e02cc <https://github.com/ninuxorg/netdiff/commit/53e02cc>`_: flagged
  ``to_python`` of ``BaseParser`` as public
- `48d2927 <https://github.com/ninuxorg/netdiff/commit/48d2927>`_:
  refactored exceptions, added explaination in README

Version 0.3.1 [22-05-2015]
--------------------------

- `c91e4e
  <https://github.com/ninuxorg/netdiff/commit/c91e4e48917c6503fc490e725da1574cb5c549fe>`_:
  corrected weight in ``OlsrParser``
- `#22 <https://github.com/ninuxorg/netdiff/pull/22>`_: added subtraction
  operator as a shortcut to diff function
- `be9f476 <https://github.com/ninuxorg/netdiff/commit/be9f476>`_:
  corrected ``MANIFEST.in`` to fix egg builds

Version 0.3 [15-05-2015]
------------------------

- `#18 <https://github.com/ninuxorg/netdiff/pull/18>`_: added CNML parser
- `#17 <https://github.com/ninuxorg/netdiff/pull/17>`_: added BMX6 (b6m
  tool) parser
- `#16 <https://github.com/ninuxorg/netdiff/pull/16>`_: added
  ``NetParserJsonException`` which is raised if no JSON object can be
  decoded in ``_to_python``
- `#14 <https://github.com/ninuxorg/netdiff/pull/14>`_: replaced
  ``startswith`` string method with ``urlparse`` module for URL scheme
  recognition

Version 0.2 [08-05-2015]
------------------------

- `#12 <https://github.com/ninuxorg/netdiff/pull/12>`_: Added support for
  telnet urls in ``BaseParser``

Version 0.1 [02-05-2015]
------------------------

- Added ``OlsrParser``
- Added ``BatmanParser``
- Added ``NetJsonParser``
- Added ``json`` method to ``BaseParser`` which returns valid NetJSON
- Added ``diff`` function
