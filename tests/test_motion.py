"""Reading the motion photo video length from raw XMP. Needs no external tools."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from keepsake.common import container_tail_length, motion_tail_length  # noqa: E402

HEAD = ('<?xpacket begin="" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/">'
        '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about=""'
        ' xmlns:Container="http://ns.google.com/photos/1.0/container/"'
        ' xmlns:Item="http://ns.google.com/photos/1.0/container/item/"><Container:Directory><rdf:Seq>')
TAIL = '</rdf:Seq></Container:Directory></rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>'


class MotionTailTest(unittest.TestCase):
    def test_attributes_as_written_by_a_pixel(self):
        x = HEAD + (
            '<rdf:li rdf:parseType="Resource"><Container:Item Item:Semantic="Primary" Item:Length="0"/></rdf:li>'
            '<rdf:li rdf:parseType="Resource"><Container:Item Item:Semantic="MotionPhoto" Item:Length="4321"/></rdf:li>'
        ) + TAIL
        self.assertEqual(container_tail_length(x.encode()), 4321)

    def test_elements_as_rewritten_by_exiftool(self):
        x = HEAD + (
            '<rdf:li rdf:parseType="Resource"><Container:Item rdf:parseType="Resource">'
            '<Item:Length>0</Item:Length><Item:Semantic>Primary</Item:Semantic></Container:Item></rdf:li>'
            '<rdf:li rdf:parseType="Resource"><Container:Item rdf:parseType="Resource">'
            '<Item:Length>99</Item:Length><Item:Semantic>MotionPhoto</Item:Semantic></Container:Item></rdf:li>'
        ) + TAIL
        self.assertEqual(container_tail_length(x.encode()), 99)

    def test_no_container(self):
        self.assertIsNone(container_tail_length(b""))
        self.assertIsNone(container_tail_length(b"<x:xmpmeta>broken"))

    def test_flat_tags_from_newer_exiftool(self):
        d = {"XMP-GContainer:DirectoryItemSemantic": ["Primary", "MotionPhoto"],
             "XMP-GContainer:DirectoryItemLength": [0, 555]}
        self.assertEqual(motion_tail_length(d), 555)
        self.assertEqual(motion_tail_length({"XMP-GCamera:MicroVideoOffset": 77}), 77)
        self.assertIsNone(motion_tail_length({}))


if __name__ == "__main__":
    unittest.main()
