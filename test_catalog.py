import unittest

from catalog import lookup


class CatalogTests(unittest.TestCase):
    def test_collection_and_detail_match(self):
        status, data = lookup("/v1/catalog")
        self.assertEqual(status, 200)
        self.assertTrue(data["simulated"])
        self.assertEqual(data["currency"], "EUR")
        self.assertEqual(len(data["models"]), 2)
        for model in data["models"]:
            self.assertEqual(lookup("/v1/models/" + model["id"]), (200, model))
            self.assertIsInstance(model["base"], int)
            self.assertEqual(len({f["id"] for f in model["finishes"]}), 4)
            for key in ("memory", "storage"):
                self.assertEqual(model[key][0]["extra"], 0)
                self.assertTrue(all(opt["extra"] >= 0 for opt in model[key]))

    def test_unknown_model(self):
        self.assertEqual(lookup("/v1/models/does-not-exist")[0], 404)

    def test_health(self):
        self.assertEqual(
            lookup("/health?probe=1"), (200, {"ok": True, "service": "catalog-python"})
        )
