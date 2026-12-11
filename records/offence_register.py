from dataclasses import dataclass


@dataclass
class Offence:
    registration: str
    road_code: str
    time: int
    offence_type: str
    committed_speed: float | None = None
    reported_by: str | None = None


class OffenceRegister:
    """Keeps unique committed offences and the subset that were detected."""

    def __init__(self):
        self._committed = {}
        self._reported = {}

    def record_committed(self, vehicle, road, time, offence_type):
        key = (vehicle.registration, road.code, offence_type)
        if key not in self._committed:
            self._committed[key] = Offence(
                vehicle.registration, road.code, time, offence_type,
                vehicle.actual_speed, None
            )
        return self._committed[key]

    def report(self, vehicle, road, time, offence_type, reported_by):
        key = (vehicle.registration, road.code, offence_type)
        if key not in self._committed:
            self.record_committed(vehicle, road, time, offence_type)
        if key not in self._reported:
            original = self._committed[key]
            self._reported[key] = Offence(
                original.registration, original.road_code, original.time,
                original.offence_type, original.committed_speed, reported_by
            )

    @property
    def committed(self):
        return list(self._committed.values())

    @property
    def reported(self):
        return list(self._reported.values())

    @property
    def undetected(self):
        return [item for key, item in self._committed.items() if key not in self._reported]

    def count_by_vehicle(self, registration):
        return sum(item.registration == registration for item in self.reported)

    def count_by_unit(self, unit_name):
        return sum(item.reported_by == unit_name for item in self.reported)

    def count_by_type(self, offence_type):
        return sum(item.offence_type == offence_type for item in self.reported)

    def detection_rate(self):
        if not self.committed:
            return 0.0
        return len(self.reported) / len(self.committed) * 100
