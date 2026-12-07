"""Basic checks for the reconstructed educational pipeline (synthetic data only)."""
import unittest

from src.data_preprocessing import make_demo_dataset, prepare_features
from src.model_training import train_model


class PipelineTests(unittest.TestCase):
    def test_demo_dataset_has_expected_shape_and_labels(self):
        data = make_demo_dataset(n_samples=100, random_state=7)
        self.assertEqual(data.shape, (100, 9))
        self.assertEqual(set(data["label"].unique()), {"normal", "attack"})

    def test_preprocessing_returns_numeric_features_and_two_classes(self):
        data = make_demo_dataset(n_samples=100, random_state=7)
        X, y = prepare_features(data, "label")
        self.assertEqual(len(X), 100)
        self.assertEqual(len(y), 100)
        self.assertGreaterEqual(X.shape[1], 1)
        self.assertEqual(y.nunique(), 2)

    def test_training_returns_predictions(self):
        data = make_demo_dataset(n_samples=100, random_state=7)
        X, y = prepare_features(data, "label")
        model, X_test, y_test, predictions, encoder = train_model(X, y)
        self.assertEqual(len(y_test), len(predictions))
        self.assertGreater(len(predictions), 0)
        self.assertEqual(len(encoder.classes_), 2)


if __name__ == "__main__":
    unittest.main()
