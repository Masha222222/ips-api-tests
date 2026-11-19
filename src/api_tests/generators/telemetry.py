from datetime import datetime, timezone

from api_tests.models.pumps import TelemetryRequest


class TelemetryGenerator:
    def normal_glucose(self):
        """Измерение с нормальной глюкозой 6.0 ммоль/л."""
        return TelemetryRequest(
            glucose_value=6.0,
            glucose_unit="mmol/L",
            timestamp=datetime.now(timezone.utc),
        )