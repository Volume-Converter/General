class VolumeController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def convert(self, option):
        value_str = self.view.get_value().replace(",", ".")

        try:
            value = float(value_str)
        except:
            self.view.show_error("Enter a valid number . . .")
            return

        if value == 0:
            self.view.show_error("Value cannot be 0 . . .")
            return

        if value < 0:
            self.view.show_error("Value must be positive . . .")
            return

        if option == 1:
            result = self.model.liters_to_milliliters(value)
            text = f"{value} liters = {result:.2f} ml"
        elif option == 2:
            result = self.model.milliliters_to_liters(value)
            text = f"{value} ml = {result:.3f} liters"
        elif option == 3:
            result = self.model.liters_to_cubic_meters(value)
            text = f"{value} liters = {result:.3f} m^3"
        elif option == 4:
            result = self.model.cubic_meters_to_liters(value)
            text = f"{value} m^3 = {result:.1f} liters"
        else:
            return

        self.view.show_result(text)
