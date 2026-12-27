import unittest
from inspect import unwrap
from postmark import LETTER, extract_wishes, check_nice_list, assign_gift, postmark


class TestTube(unittest.TestCase):
    def test_reference(self):
        wishes = unwrap(extract_wishes)(None, LETTER)
        self.assertEqual(wishes["wishes"], ["BIK", "CHM", "PUP"])
        output = unwrap(assign_gift)(None, unwrap(check_nice_list)(None, wishes))
        self.assertEqual(output["niceScore"], 92)
        self.assertEqual(output["giftCode"], "GIFT-BIK-0042")

    def test_order(self):
        found = unwrap(extract_wishes)(None, {**LETTER, "text": "puppy, KITE, kITe, chemistry SET"})
        self.assertEqual(found["wishes"], ["CHM", "KIT", "PUP"])

    def test_scores(self):
        for child, score in (("Bo", 50), ("Cy", 31)):
            scored = unwrap(check_nice_list)(None, unwrap(extract_wishes)(None, {**LETTER, "child": child}))
            self.assertEqual(scored["niceScore"], score)
            self.assertEqual(unwrap(assign_gift)(None, scored)["giftCode"], "COAL-0042")

    def test_boundary(self):
        for score, prefix in ((69, "COAL"), (70, "GIFT-KIT")):
            changed = {"letterId": "L-0007", "wishes": ["KIT"], "niceScore": score}
            self.assertEqual(unwrap(assign_gift)(None, changed)["giftCode"], prefix + "-0007")

    def test_incomplete_mail(self):
        for payload in ({"letterId": "L-33X"}, {"text": "Please send pie."}):
            with self.assertRaises(ValueError):
                unwrap(extract_wishes)(None, {**LETTER, **payload})
        with self.assertRaises(ValueError):
            unwrap(check_nice_list)(None, {"child": "Unknown"})

    def test_handoffs(self):
        class Probe:
            def call_activity(self, fn, *, input):
                return (fn, input)
        flow = unwrap(postmark)(Probe(), LETTER)
        self.assertEqual(next(flow), (extract_wishes, LETTER))
        a, b, c = object(), object(), object()
        self.assertEqual(flow.send(a), (check_nice_list, a))
        self.assertEqual(flow.send(b), (assign_gift, b))
        with self.assertRaises(StopIteration) as done:
            flow.send(c)
        self.assertIs(done.exception.value, c)
