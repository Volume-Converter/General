class VolumeModel:
    def liters_to_milliliters(self, liters):
        return liters * 1000

    def milliliters_to_liters(self, ml):
        return ml / 1000

    def liters_to_cubic_meters(self, liters):
        return liters / 1000

    def cubic_meters_to_liters(self, m3):
        return m3 * 1000
 