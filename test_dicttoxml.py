from __future__ import unicode_literals

import unittest
from xml.etree import ElementTree

from dicttoxml import dicttoxml


class XmlCharacterTests(unittest.TestCase):
    def test_forbidden_characters_raise(self):
        for char in ('\x00', '\x08', '\x0b', '\x0c', '\x0e', '\x1f', '\ufffe', '\uffff'):
            for cdata in (False, True):
                for return_bytes in (False, True):
                    with self.assertRaises(ValueError) as error:
                        dicttoxml({'log': ['a' + char + 'b']}, cdata=cdata,
                                  return_bytes=return_bytes)
                    self.assertIn('U+%04X' % ord(char), str(error.exception))

    def test_legal_whitespace_and_unicode(self):
        text = 'a\tb\nc\rd & < \u2603'
        for cdata in (False, True):
            root = ElementTree.fromstring(dicttoxml({'log': text}, cdata=cdata))
            self.assertEqual(root.find('log').text, text.replace('\r', '\n'))
