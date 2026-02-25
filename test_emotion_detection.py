import unittest
from emotion_detection import emotion_detector

class TestEmotionDetector(unittest.TestCase):

    def test_happy(self):
        result = emotion_detector("I am very happy today")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_sad(self):
        result = emotion_detector("I am very sad")
        self.assertEqual(result["dominant_emotion"], "sadness")

    def test_empty(self):
        result = emotion_detector("")
        self.assertEqual(result["status_code"], 400)

if __name__ == "__main__":
    unittest.main()