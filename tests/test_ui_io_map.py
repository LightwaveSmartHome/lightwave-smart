import unittest

from lightwave_smart.device import LWRFUiIOMapFeature


def _io_map(channel=0, channel_count=2):
    lw_feature = {"attributes": {"type": "uiIOMap", "channel": channel}}
    return LWRFUiIOMapFeature("fs-uiIOMap", lw_feature, None, channel_count)


class UiIOMapTests(unittest.TestCase):
    def test_mapped_inputs(self):
        feature = _io_map()
        feature.update_feature_state(0x0303)
        self.assertTrue(feature.channel_input_mapped)

    def test_zero_means_every_gang_is_demapped(self):
        feature = _io_map()
        feature.update_feature_state(0x0303)
        feature.update_feature_state(0)
        self.assertFalse(feature.channel_input_mapped)

    def test_no_value_keeps_the_last_mapping(self):
        feature = _io_map()
        feature.update_feature_state(None)
        self.assertTrue(feature.channel_input_mapped)


if __name__ == "__main__":
    unittest.main()
