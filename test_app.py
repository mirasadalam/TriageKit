import unittest
import app


class DemoTest(unittest.TestCase):
    def test_page(self):
        self.assertIn("<article>", app.render(app.example))
        self.assertIn("&lt;script&gt;", app.render("<script>"))
