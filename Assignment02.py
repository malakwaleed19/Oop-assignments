# Classes
import copy


def fmt(n):
    """Show 3.0 as 3 and 3.5 as 3.5"""
    return int(n) if float(n).is_integer() else n


# Create Class: DeliveryAddress (same as Assignment 01)
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


# Create Class: Shipment (base class)
class Shipment:
    TypeName = "Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address):
        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0
        self.__delivery_fee = 0
        self.__destination = ""
        self.Description = description
        self.Weight = weight
        self.__set_fee(delivery_fee)
        self.Destination = destination
        self.DeliveryAddress = delivery_address

    # TrackingCode: read-only
    @property
    def TrackingCode(self):
        return self.__tracking_code

    # Description: cannot be empty or whitespace
    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = value

    # Weight: must be greater than 0
    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    # DeliveryFee: public getter, private setter, must be greater than 0
    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    def __set_fee(self, value):
        if value <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = value

    # Destination: cannot be empty or whitespace
    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Destination cannot be empty.")
        self.__destination = value

    # EstimatedCost: calculated property (virtual, overridden in subclasses)
    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    # Extra lines that subclasses add between Delivery Fee and Estimated Cost
    def _extra_lines(self):
        return []

    def PrintShipment(self):
        print(self.TypeName)
        print()
        print(f"Tracking Code : {self.TrackingCode}")
        print(f"Description   : {self.Description}")
        print(f"Weight        : {fmt(self.Weight)} KG")
        print(f"Delivery Fee  : {fmt(self.DeliveryFee)} EGP")
        for label, value in self._extra_lines():
            print(f"{label:<14}: {value}")
        print(f"Estimated Cost: {fmt(self.EstimatedCost)} EGP")


# Create Class: StandardShipment
class StandardShipment(Shipment):
    TypeName = "Standard Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)


# Create Class: ExpressShipment
class ExpressShipment(Shipment):
    TypeName = "Express Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.__extra_fee = 0
        self.ExtraFee = extra_fee

    # ExtraFee: must be >= 0
    @property
    def ExtraFee(self):
        return self.__extra_fee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if value < 0:
            raise ValueError("Extra fee must be greater than or equal to 0.")
        self.__extra_fee = value

    # Override: DeliveryFee + (Weight x 5) + ExtraFee
    @property
    def EstimatedCost(self):
        return super().EstimatedCost + self.ExtraFee

    def _extra_lines(self):
        return [("Extra Fee", f"{fmt(self.ExtraFee)} EGP")]


# Create Class: InternationalShipment
class InternationalShipment(Shipment):
    TypeName = "International Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.__destination_country = ""
        self.__customs_fee = 0
        self.DestinationCountry = destination_country
        self.CustomsFee = customs_fee

    # DestinationCountry: cannot be null, empty or whitespace
    @property
    def DestinationCountry(self):
        return self.__destination_country

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if value is None or value.strip() == "":
            raise ValueError("Destination country cannot be empty.")
        self.__destination_country = value

    # CustomsFee: must be >= 0
    @property
    def CustomsFee(self):
        return self.__customs_fee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if value < 0:
            raise ValueError("Customs fee must be greater than or equal to 0.")
        self.__customs_fee = value

    # Override: DeliveryFee + (Weight x 5) + CustomsFee
    @property
    def EstimatedCost(self):
        return super().EstimatedCost + self.CustomsFee

    def _extra_lines(self):
        return [("Dest. Country", self.DestinationCountry),
                ("Customs Fee", f"{fmt(self.CustomsFee)} EGP")]


# Create Class: DeliveryCenter
class DeliveryCenter:
    CAPACITY = 20

    def __init__(self, center_name):
        self.CenterName = center_name
        self.__shipments = [None] * DeliveryCenter.CAPACITY  # private array

    # Indexer: get (None if invalid index)
    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.CAPACITY:
            return self.__shipments[index]
        return None

    # Indexer: set (does nothing if invalid index)
    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.CAPACITY:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def FindShipment(self, tracking_code):
        for s in self.__shipments:
            if s is not None and s.TrackingCode == tracking_code:
                return s
        return None

    def RemoveShipment(self, tracking_code):
        for i in range(DeliveryCenter.CAPACITY):
            s = self.__shipments[i]
            if s is not None and s.TrackingCode == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def PrintAllShipments(self):
        print("=" * 42)
        print(f"Delivery Center : {self.CenterName}")
        print("=" * 42)
        first = True
        for s in self.__shipments:
            if s is None:
                continue
            if not first:
                print()
                print("-" * 42)
                print()
            s.PrintShipment()
            first = False
        if first:
            print("No shipments.")


# Input helpers (retry until the value is valid)
def ask(prompt, cast=str, check=None, error="Invalid value, try again."):
    while True:
        try:
            value = cast(input(prompt))
            if check is None or check(value):
                return value
        except ValueError:
            pass
        print(error)


def not_empty(s):
    return s.strip() != ""


def read_common(n_title):
    print(f"\n--- {n_title} ---")
    code = ask("Tracking code: ", str, not_empty, "Cannot be empty.")
    desc = ask("Description: ", str, not_empty, "Cannot be empty.")
    weight = ask("Weight (KG): ", float, lambda x: x > 0, "Must be greater than 0.")
    fee = ask("Delivery fee (EGP): ", float, lambda x: x > 0, "Must be greater than 0.")
    dest = ask("Destination: ", str, not_empty, "Cannot be empty.")
    city = ask("City: ", str, not_empty, "Cannot be empty.")
    street = ask("Street: ", str, not_empty, "Cannot be empty.")
    building = ask("Building number: ", int, lambda x: x > 0, "Must be greater than 0.")
    return code, desc, weight, fee, dest, DeliveryAddress(city, street, building)


# main
def main():
    # Console Application Code
    name = ask("Enter Delivery Center Name:\n", str, not_empty, "Cannot be empty.")
    center = DeliveryCenter(name)

    # Standard shipment
    standard = StandardShipment(*read_common("Standard Shipment"))

    # Express shipment
    common = read_common("Express Shipment")
    extra = ask("Extra fee (EGP): ", float, lambda x: x >= 0, "Must be 0 or more.")
    express = ExpressShipment(*common, extra)

    # International shipment
    common = read_common("International Shipment")
    country = ask("Destination country: ", str, not_empty, "Cannot be empty.")
    customs = ask("Customs fee (EGP): ", float, lambda x: x >= 0, "Must be 0 or more.")
    international = InternationalShipment(*common, country, customs)

    print()
    for s in (standard, express, international):
        if center.AddShipment(s):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")

    print()
    center.PrintAllShipments()

    # Search
    print("\n===== Search =====")
    code = input("Enter a tracking code to search: ").strip()
    found = center.FindShipment(code)
    if found is not None:
        print()
        found.PrintShipment()
    else:
        print("Shipment not found.")

    # Remove
    print("\n===== Remove =====")
    code = input("Enter a tracking code to remove: ").strip()
    if center.RemoveShipment(code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")

    print("\n===== Remaining Shipments =====")
    center.PrintAllShipments()


main()
