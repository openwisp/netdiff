import os
import unittest
from json import JSONDecodeError

import responses
from requests.exceptions import ConnectionError
from telnetlib3 import telnetlib as telnetlib3

from netdiff import get_version
from netdiff.exceptions import ConversionException, NetJsonError, TopologyRetrievalError
from netdiff.parsers import base
from netdiff.parsers.base import BaseParser
from netdiff.utils import _netjson_networkgraph

try:
    from unittest import mock
except ImportError:
    import mock


class TestBaseParser(unittest.TestCase):
    """BaseParser tests"""

    def test_telnet_uses_telnetlib3(self):
        self.assertIs(base.telnetlib, telnetlib3)

    def _load_contents(self, file):
        return open(os.path.abspath(file)).read()

    def test_version(self):
        get_version()

    def test_no_data_supplied(self):
        with self.assertRaises(ValueError):
            BaseParser()

    def test_parse_file(self):
        dir = os.path.dirname(os.path.realpath(__file__))
        path = "{0}/static/olsr-2-links.json".format(dir)
        p = BaseParser(file=path)
        self.assertIsInstance(p.original_data, dict)
        with self.assertRaises(TopologyRetrievalError):
            BaseParser(file="../wrong.json")

    @responses.activate
    def test_parse_http(self):
        responses.add(
            responses.GET,
            "http://localhost:9090",
            body=self._load_contents("tests/static/olsr-2-links.json"),
        )
        p = BaseParser(url="http://localhost:9090")
        self.assertIsInstance(p.original_data, dict)

    @responses.activate
    def test_topology_retrieval_error_http_404(self):
        responses.add(responses.GET, "http://404.com", body="not found", status=404)
        with self.assertRaises(TopologyRetrievalError):
            BaseParser(url="http://404.com")

    @responses.activate
    def test_topology_retrieval_error_http(self):
        def request_callback(request):
            raise ConnectionError("test exception")

        responses.add_callback(
            responses.GET, "http://connectionerror.com", callback=request_callback
        )
        with self.assertRaises(TopologyRetrievalError) as error:
            BaseParser(url="http://connectionerror.com")
        self.assertIsInstance(error.exception.__cause__, ConnectionError)

    @mock.patch("netdiff.parsers.base.telnetlib.Telnet")
    def test_telnet_retrieval_error(self, MockClass):
        MockClass.side_effect = ValueError("testing exception")
        with self.assertRaises(TopologyRetrievalError) as error:
            BaseParser(url="telnet://wrong.com")
        self.assertIs(error.exception.__cause__, MockClass.side_effect)

    @mock.patch("netdiff.parsers.base.telnetlib.Telnet")
    def test_telnet_retrieval(self, MockClass):
        telnet = MockClass.return_value
        telnet.read_all.return_value = b"{}"
        parser = BaseParser(url="telnet://127.0.0.1:23")
        self.assertIsInstance(parser.original_data, dict)
        MockClass.assert_called_once_with("127.0.0.1", 23, timeout=None)
        telnet.write.assert_called_once_with(b"\r\n")
        telnet.read_all.assert_called_once_with()
        telnet.close.assert_called_once_with()

    def test_topology_retrieval_error_file(self):
        with self.assertRaises(TopologyRetrievalError) as error:
            BaseParser(file="./tests/static/wrong.json")
        self.assertIsInstance(error.exception.__cause__, FileNotFoundError)

    def test_parse_json_string(self):
        p = BaseParser(data="{}")
        self.assertIsInstance(p.original_data, dict)
        p = BaseParser(data="{}")
        self.assertIsInstance(p.original_data, dict)

    def test_parse_dict(self):
        p = BaseParser(data={})
        self.assertIsInstance(p.original_data, dict)

    def test_parse_conversion_exception(self):
        with self.assertRaises(ConversionException) as error:
            BaseParser(data="wrong [] ; .")
        self.assertIsInstance(error.exception.__cause__, JSONDecodeError)

    def test_parse_error(self):
        with self.assertRaises(ConversionException):
            BaseParser(data=8)

    def test_parse_not_implemented(self):
        class MyParser(BaseParser):
            pass

        with self.assertRaises(NotImplementedError):
            MyParser(data="{}")

    def test_json_not_implemented(self):
        p = BaseParser(data="{}")
        with self.assertRaises(NotImplementedError):
            p.json()

    def test_netjson_networkgraph_func(self):
        with self.assertRaises(NetJsonError):
            _netjson_networkgraph(None, None, None, None, [], [])
        with self.assertRaises(NetJsonError):
            _netjson_networkgraph("bgp", None, None, None, [], [])

    @responses.activate
    def test_topology_retrieval_error_http_invalid_utf8(self):
        url = "http://localhost:9090"
        responses.add(responses.GET, url, body=b'{"label":"\xff"}')
        with self.assertRaisesRegex(
            TopologyRetrievalError,
            "Could not decode the topology HTTP response as UTF-8: "
            "invalid start byte at position 10",
        ) as error:
            BaseParser(url=url)
        self.assertIsInstance(error.exception.__cause__, UnicodeDecodeError)
        self.assertEqual(error.exception.__cause__.start, 10)
