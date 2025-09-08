from rich.text import Text
from wizard.constants import FIVE_SHADES_RED_TO_GREEN
from bisect import bisect_right


class ColorUtils():
    @staticmethod
    def int_list_to_gradient_str_list(nums: list[int]) -> list[Text]:
        """
        Convert a list of numbers to a list of stringified numbers coloured
        based on their percentile in the overall list
        """
        smallest, largest = min(nums), max(nums)
        diff = (largest - smallest)
        percentiles = [(n - smallest) / diff if diff != 0 else 1 for n in nums]
        return [
            ColorUtils.color_text_by_success(n, p)
            for n, p in zip(nums, percentiles)
        ]

    @staticmethod
    def color_text_by_success(txt: str | int, percentile: float) -> Text:
        """
        Create a text object colored according to a 'success' percentile.
        Higher percentiles lead to more green shades while lower percentiles
        lead to more red shades
        """
        return Text(
            str(txt),
            style=ColorUtils.shade_for_percentile(percentile)
        )

    @staticmethod
    def shade_for_percentile(
        percentile: float,
        shades=FIVE_SHADES_RED_TO_GREEN
    ) -> str:
        """
        Converts a percentile into color string at roughly the same percentile
        in a provided list
        """
        p = max(0.0, min(percentile, 1.0))
        BREAKS = [i * (1 / len(shades))for i in range(1, len(shades))]
        idx = bisect_right(BREAKS, p)
        return shades[idx]
